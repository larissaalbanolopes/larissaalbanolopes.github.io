import pytest
from conftest import faded_elements
from playwright.sync_api import expect

SECTIONS = {"Work": "work", "About": "about", "Skills": "skills", "Get in touch": "contact"}


def settle(page):
    """Wait until scrolling stops."""
    page.evaluate(
        """async () => { let y;
           do { y = scrollY; await new Promise(done => setTimeout(done, 500)) } while (y !== scrollY) }"""
    )


def assert_arrived(page, section):
    settle(page)
    top = page.locator(f"#{section}").bounding_box()["y"]
    at_bottom = page.evaluate("innerHeight + scrollY >= document.documentElement.scrollHeight - 1")
    # The last section cannot rise to 76px when the page ends first.
    assert top == pytest.approx(76, abs=1) or (at_bottom and top > 76)


@pytest.mark.parametrize("name", SECTIONS)
def test_navigation_reaches_the_section(visit, name):
    page = visit(768, 1024)
    page.get_by_role("navigation").get_by_role("link", name=name).click()
    assert_arrived(page, SECTIONS[name])
    expect(page.get_by_role("navigation").get_by_role("link", name=name)).to_have_attribute("aria-current", "true")


@pytest.mark.parametrize("name, section", [("About me", "about"), ("Get in touch", "contact")])
def test_opening_buttons_reach_the_section(visit, size, name, section):
    page = visit(*size)
    page.get_by_role("main").get_by_role("link", name=name).click()
    assert_arrived(page, section)


def test_current_section_follows_the_scroll(visit):
    page = visit()
    links = page.get_by_role("navigation").get_by_role("link")
    current = page.locator("nav [aria-current]")
    expect(current).to_have_count(0)
    page.locator("#skills").evaluate("e => e.scrollIntoView({behavior: 'instant'})")
    expect(current).to_have_text("Skills")
    expect(links.nth(2)).to_have_css("color", "rgb(108, 197, 247)")
    page.evaluate("scrollTo({top: 0, behavior: 'instant'})")
    expect(current).to_have_count(0)


def test_phone_navigation_shows_work_and_about(visit):
    page = visit(390, 844)
    assert page.get_by_role("navigation").get_by_role("link").all_inner_texts() == ["Work", "About"]


def test_headings_are_in_order(visit):
    levels = visit().evaluate(
        "[...document.querySelectorAll('h1,h2,h3,h4,h5,h6')].filter(h => h.offsetParent).map(h => +h.tagName[1])"
    )
    assert levels[0] == 1 and levels.count(1) == 1
    assert all(b - a <= 1 for a, b in zip(levels, levels[1:]))


def test_buttons_and_navigation_are_easy_to_touch(visit, size):
    page = visit(*size)
    for link in page.get_by_role("link").all():
        assert link.bounding_box()["height"] >= 44, link.inner_text()


def test_text_contrast_is_at_least_4_5(visit, size):
    low = visit(*size, reduced_motion="reduce").evaluate(
        """() => {
          const rgb = c => c.match(/[\\d.]+/g).map(Number);
          const light = ([r, g, b]) => [r, g, b].map(v => v / 255)
            .map(v => v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4)
            .reduce((sum, v, i) => sum + v * [0.2126, 0.7152, 0.0722][i], 0);
          const behind = e => {
            for (; e; e = e.parentElement) {
              const c = rgb(getComputedStyle(e).backgroundColor);
              if (c.length < 4 || c[3] > 0.5) return c;
              // A gradient: measure against its lightest color, the worst case here.
              const stops = getComputedStyle(e).backgroundImage.match(/rgb\\([^)]+\\)/g);
              if (stops) return stops.map(rgb).sort((a, b) => light(b) - light(a))[0];
            }
            return [16, 21, 28];
          };
          return [...document.querySelectorAll('body *')]
            .filter(e => !e.closest('[aria-hidden], h1, svg') && e.offsetParent !== null
              && [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()))
            .map(e => {
              const [a, b] = [light(rgb(getComputedStyle(e).color)), light(behind(e))].sort((x, y) => y - x);
              return [e.textContent.trim().slice(0, 30), (a + 0.05) / (b + 0.05)];
            })
            .filter(([, ratio]) => ratio < 4.5);
        }"""
    )
    assert low == []


def test_blocks_fade_in_once_as_they_come_into_view(visit):
    page = visit()
    block = page.get_by_role("region", name="What I bring").get_by_role("heading", name="Soft skills").locator("..")
    expect(block).to_have_css("opacity", "0")
    block.evaluate("e => e.scrollIntoView({behavior: 'instant'})")
    expect(block).to_have_css("opacity", "1")
    page.evaluate("scrollTo({top: 0, behavior: 'instant'})")
    page.wait_for_timeout(200)
    expect(block).to_have_css("opacity", "1")


def test_reduced_motion_shows_every_block_from_the_start(visit, size):
    page = visit(*size, reduced_motion="reduce")
    assert faded_elements(page) == 0


@pytest.mark.parametrize("name", SECTIONS)
def test_clicked_section_stays_marked_on_tall_screens(visit, name):
    page = visit(1920, 1200)
    link = page.get_by_role("navigation").get_by_role("link", name=name)
    link.click()
    settle(page)
    expect(link).to_have_attribute("aria-current", "true")
