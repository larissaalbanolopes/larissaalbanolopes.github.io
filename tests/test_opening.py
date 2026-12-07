import re

import pytest
from playwright.sync_api import expect

ROLE = "Senior Product Manager"
SENTENCE = (
    "I'm a Senior Product Manager based in São Paulo, Brazil, with 9+ years in digital products."
    " I started in UX Research and UX Design, and for nearly 5 years I've led products end-to-end, from discovery and roadmap to delivery and go-to-market."
)


def sun_top(page):
    """Where the sun sits in the document, whatever the scroll position."""
    return page.evaluate(
        "document.querySelector('[data-decor=sun]').getBoundingClientRect().top + scrollY"
    )


def wave_left(page):
    return page.locator("[data-decor=wave]").first.bounding_box()["x"]


def test_visitor_sees_who_larissa_is(visit, size):
    page = visit(*size)
    expect(page).to_have_title(re.compile("Larissa Albano Lopes"))
    expect(page.get_by_role("heading", level=1)).to_have_text("Hi, I'm Larissa.")
    expect(page.get_by_text(ROLE, exact=True).first).to_be_in_viewport()
    expect(page.get_by_text(SENTENCE, exact=True)).to_be_in_viewport()
    photo = page.get_by_role("img", name="Larissa Albano Lopes")
    expect(photo).to_be_in_viewport()
    assert photo.evaluate("e => e.naturalWidth") > 0


def test_linkedin_opens_in_a_new_tab(visit, size):
    page = visit(*size)
    link = page.get_by_role("link", name="LinkedIn", exact=True)
    page.context.route("**linkedin.com/**", lambda r: r.fulfill(body="LinkedIn"))
    with page.context.expect_page() as opened:
        link.click()
    opened.value.wait_for_load_state()
    assert opened.value.url == "https://www.linkedin.com/in/larissa-albano-lopes/"
    assert page.url.startswith("http://127.0.0.1")


def test_every_internal_link_has_a_destination(visit):
    page = visit()
    missing = page.evaluate(
        """[...document.querySelectorAll('a[href^="#"]')]
           .map(a => a.getAttribute('href').slice(1))
           .filter(id => !document.getElementById(id))"""
    )
    assert missing == []


@pytest.mark.parametrize("width", [320, 359, 390, 420, 720, 768, 860, 960, 1060, 1440, 1920])
def test_nothing_scrolls_sideways(visit, width):
    page = visit(width, 800)
    page.mouse.wheel(500, 0)
    page.wait_for_timeout(100)
    assert page.evaluate("scrollX") == 0
    for text in (ROLE, SENTENCE, "Hi, I'm Larissa."):
        box = page.get_by_text(text, exact=True).first.bounding_box()
        assert box["x"] >= 0 and box["x"] + box["width"] <= width


def test_nothing_is_cut_off_at_200_percent_zoom(visit):
    # 200% zoom on a 1440 by 900 screen leaves 720 by 450 CSS pixels.
    page = visit(720, 450)
    link = page.get_by_role("link", name="LinkedIn", exact=True)
    link.scroll_into_view_if_needed()
    expect(link).to_be_in_viewport(ratio=1)


@pytest.mark.parametrize("width, sun", [(1440, 300), (1060, 220), (960, 200), (390, 200)])
def test_sun_size_follows_the_screen(visit, width, sun):
    page = visit(width, 900)
    assert page.locator("[data-decor=sun]").evaluate("e => e.offsetWidth") == sun


@pytest.mark.parametrize("width, photo", [(1440, 104), (721, 104), (720, 76)])
def test_photo_size_follows_the_screen(visit, width, photo):
    page = visit(width, 900)
    frame = page.locator("[data-photo-frame]").bounding_box()
    assert (frame["width"], frame["height"]) == (photo, photo)


def test_narrowest_screens_show_only_the_logo(visit):
    brand_name = lambda page: page.get_by_role("banner").get_by_text("Larissa Albano Lopes")
    expect(brand_name(visit(360, 800))).to_be_visible()
    page = visit(359, 800)
    expect(brand_name(page)).to_be_hidden()
    expect(page.get_by_role("link", name="Larissa Albano Lopes, home")).to_be_visible()


def test_navigation_stays_at_the_top(visit):
    page = visit(1440, 400)
    page.evaluate("scrollTo(0, 200)")
    assert page.get_by_role("banner").bounding_box()["y"] == 0


def test_missing_photo_becomes_a_silhouette_without_moving_anything(visit, size):
    title = lambda page: page.get_by_role("heading", level=1).bounding_box()
    expected = title(visit(*size))
    page = visit(*size, before=lambda p: p.route("**/photo.jpg", lambda r: r.abort()))
    expect(page.get_by_test_id("silhouette")).to_be_visible()
    expect(page.get_by_test_id("photo")).to_be_hidden()
    expect(page.get_by_role("img", name="Larissa Albano Lopes")).to_be_visible()
    assert title(page) == expected


def test_missing_fonts_still_show_the_text_in_the_same_place(visit, size):
    def top_of_link(page):
        page.wait_for_load_state("networkidle")
        return page.get_by_role("link", name="LinkedIn", exact=True).bounding_box()["y"]

    expected = top_of_link(visit(*size))
    page = visit(*size, before=lambda p: p.route("**/*.woff2", lambda r: r.abort()))
    expect(page.get_by_text(SENTENCE, exact=True)).to_be_in_viewport()
    assert top_of_link(page) == expected


def test_sun_descends_with_the_scroll_and_rises_again(visit):
    page = visit(1440, 400)
    start = sun_top(page)
    page.evaluate("scrollTo({top: 100, behavior: 'instant'})")
    page.wait_for_function("scrollY === 100")
    page.wait_for_timeout(100)
    assert sun_top(page) - start == pytest.approx(30, abs=1)
    page.evaluate("scrollTo({top: 0, behavior: 'instant'})")
    page.wait_for_timeout(100)
    assert sun_top(page) == pytest.approx(start, abs=1)


def test_sun_stops_descending_at_190_pixels(visit):
    page = visit(1440, 400)
    start = sun_top(page)
    page.add_style_tag(content="body { padding-bottom: 3000px }")
    page.evaluate("scrollTo({top: 2000, behavior: 'instant'})")
    page.wait_for_timeout(100)
    assert sun_top(page) - start == pytest.approx(190, abs=1)


def test_sea_moves_on_its_own(visit):
    page = visit()
    before = wave_left(page)
    page.wait_for_timeout(300)
    assert wave_left(page) < before


def test_reduced_motion_stops_everything(visit, size):
    page = visit(size[0], 400, reduced_motion="reduce")
    wave, sun = wave_left(page), sun_top(page)
    page.evaluate("scrollTo(0, 100)")
    page.wait_for_timeout(300)
    assert wave_left(page) == wave
    assert sun_top(page) == sun
    assert page.evaluate("document.getAnimations().length") == 0
    expect(page.get_by_text(SENTENCE, exact=True)).to_be_visible()


def test_opening_works_without_javascript(visit, size):
    page = visit(*size, java_script_enabled=False)
    expect(page.get_by_text(SENTENCE, exact=True)).to_be_visible()
    expect(page.get_by_role("img", name="Larissa Albano Lopes")).to_be_visible()
    expect(page.get_by_role("link", name="LinkedIn", exact=True)).to_be_visible()


def test_keyboard_reaches_every_link_in_order_with_a_visible_focus(visit, size):
    page = visit(*size)
    reached = []
    stops = page.locator('a:visible, main summary:visible, header button:visible').count()
    for _ in range(stops):
        page.keyboard.press("Tab")
        focus = page.evaluate(
            """() => { const s = getComputedStyle(document.activeElement);
               const jobs = [...document.querySelectorAll('.job summary')].indexOf(document.activeElement);
               return [jobs < 0 ? document.activeElement.innerText.trim() : `job ${jobs + 1}`, s.outlineStyle,
                       s.outlineWidth, s.outlineColor, s.outlineOffset] }"""
        )
        reached.append(focus[0])
        assert focus[1:] == ["solid", "2px", "rgb(255, 203, 82)", "3px"]
    sections = ["Case studies", "How I work", "Experience", "Education", "Skills", "Get in touch"]
    bar = sections if size[0] > 860 else ["Menu"]
    jobs = [f"job {n}" for n in range(1, 9)]
    assert reached == [
        "Larissa Albano Lopes", *bar, "See my work", "How I work", "Get in touch",
            "LinkedIn", "Download resume", "Read the case study", "Read the case study",
            *jobs, "Email me", "Connect on LinkedIn",
    ]


def test_links_are_easy_to_touch(visit):
    page = visit(390, 844)
    assert page.get_by_role("link", name="LinkedIn", exact=True).bounding_box()["height"] >= 44


def test_screen_readers_skip_the_decoration(visit, size):
    page = visit(*size)
    tree = page.locator("body").aria_snapshot()
    assert not re.search("[♈-♓]", tree)
    assert tree.count("img") == 1


def test_first_visit_talks_to_no_other_site(visit, size):
    asked = []
    page = visit(*size, before=lambda p: p.on("request", lambda r: asked.append(r.url)))
    page.wait_for_load_state("networkidle")
    assert [u for u in asked if not u.startswith("http://127.0.0.1")] == []


def test_page_loads_without_errors(visit, size):
    errors = []

    def listen(page):
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("response", lambda r: errors.append(r.url) if r.status >= 400 else None)

    visit(*size, before=listen).wait_for_load_state("networkidle")
    assert errors == []
