import re

import pytest
from conftest import settle
from playwright.sync_api import expect

TITLE = "AI essay grading that keeps teachers in control"
SUBTITLE = "How we brought AI to essay grading for Brazil's national college entrance exam (ENEM)."
HOME_TITLE = "Larissa Albano Lopes | Senior Product Manager"


def title(page):
    return page.get_by_role("heading", level=1)


def top_of(page, selector):
    settle(page)
    return page.locator(selector).bounding_box()["y"]


def open_case(page):
    page.get_by_role("link", name="Read the case study").first.click()
    expect(title(page)).to_have_text(TITLE)


def assert_home(page):
    expect(title(page)).to_have_text("Hi, I'm Larissa.")
    expect(page).to_have_title(HOME_TITLE)


@pytest.mark.parametrize("name", ["See my work", "Case studies"])
def test_work_links_reach_the_case_studies(visit, name):
    page = visit()
    page.get_by_role("link", name=name, exact=True).click()
    assert top_of(page, "#work") == pytest.approx(76, abs=1)


def test_card_shows_summary_result_and_sea_and_only_its_button_is_clickable(visit, size):
    page = visit(*size)
    card = page.get_by_role("article").filter(has_text=TITLE)
    expect(card).to_contain_text("Result:")
    expect(card.get_by_role("link")).to_have_count(1)
    cover = card.locator("img")
    cover.scroll_into_view_if_needed()
    expect(cover).to_have_js_property("complete", True)
    assert cover.evaluate("e => e.naturalWidth") > 0
    card.get_by_role("heading").click()
    assert_home(page)


def test_cards_stack_with_the_image_first_on_narrow_screens(visit):
    for width, stacked in [(861, False), (860, True)]:
        card = visit(width, 900, reduced_motion="reduce").get_by_role("article").filter(has_text=TITLE)
        cover, heading = card.locator("img").bounding_box(), card.get_by_role("heading").bounding_box()
        assert (heading["y"] >= cover["y"] + cover["height"]) is stacked


def test_case_study_opens_at_the_top_with_focus_on_its_title(visit, size):
    page = visit(*size)
    open_case(page)
    assert page.url.endswith("#case-1")
    assert page.evaluate("scrollY") == 0
    expect(title(page)).to_be_focused()
    expect(page).to_have_title(f"{TITLE} | Larissa Albano Lopes")
    expect(page.get_by_text(SUBTITLE, exact=True)).to_be_visible()


def test_case_study_has_every_part_with_outcomes_first(visit, size):
    page = visit(*size)
    open_case(page)
    assert page.get_by_role("heading", level=2).all_inner_texts() == [
        "Outcomes", "The problem", "Clients and users", "Constraints", "Process",
        "Decisions and trade-offs", "Results", "What I learned",
    ]
    expect(page.get_by_role("term")).to_have_text(["Role", "Team", "Dates"])
    expect(page.get_by_role("definition")).to_have_text([
        "Product Manager, from discovery through post-launch",
        "Design, Engineering, AI and Data, with Assessments, Pedagogy and Marketing",
        "Second half of 2025 to 2026. Launched in March 2026.",
    ])


def test_case_study_numbers_are_public_claims(visit):
    page = visit()
    open_case(page)
    text = page.get_by_role("article").inner_text()
    assert set(re.findall(r"\d+(?:[.,]\d+)*%", text)) == {"90%", "40%", "98%", "70%", "71%", "75%", "80%"}
    # Only percentages and years: no volumes, school counts or user counts.
    assert set(re.findall(r"\d+(?:[.,]\d+)*(?![\d%.,]*%)", text)) <= {"2025", "2026"}


def test_back_to_main_page_returns_to_the_case_studies(visit, size):
    page = visit(*size)
    open_case(page)
    backs = page.get_by_role("link", name="Back to main page")
    expect(backs).to_have_count(2)
    backs.last.click()
    assert_home(page)
    assert top_of(page, "#work") == pytest.approx(76, abs=1)


@pytest.mark.parametrize("name, section", [("Case studies", "#work"), ("How I work", "#about"), ("Skills", "#skills")])
def test_navigation_links_leave_the_case_study(visit, name, section):
    page = visit(1440, 700)
    open_case(page)
    page.get_by_role("navigation").get_by_role("link", name=name).click()
    assert_home(page)
    assert top_of(page, section) == pytest.approx(76, abs=1)


def test_logo_goes_to_the_top_of_the_home(visit, size):
    page = visit(*size)
    open_case(page)
    page.evaluate("scrollTo({top: 600, behavior: 'instant'})")
    page.get_by_role("link", name="Larissa Albano Lopes, home").click()
    assert_home(page)
    assert page.evaluate("scrollY") == 0


def test_browser_back_and_forward_follow_history(visit, size):
    page = visit(*size)
    link = page.get_by_role("link", name="Read the case study").first
    link.scroll_into_view_if_needed()
    page.wait_for_timeout(800)
    place = page.evaluate("scrollY")
    open_case(page)
    page.go_back()
    assert_home(page)
    page.wait_for_function("place => Math.abs(scrollY - place) < 2", arg=place)
    page.go_forward()
    expect(title(page)).to_have_text(TITLE)


def test_reload_keeps_the_case_study(visit, size):
    page = visit(*size)
    open_case(page)
    page.reload()
    expect(title(page)).to_have_text(TITLE)


def test_direct_link_never_shows_the_home_first(visit, url):
    page = visit(before=lambda p: p.route("**/app.js", lambda r: r.abort()))
    page.goto(url + "#case-1")
    page.reload()
    # Even before the page script runs, the home is not on screen.
    expect(title(page)).to_have_text(TITLE)
    expect(page.get_by_role("heading", name="How I work")).to_be_hidden()


@pytest.mark.parametrize("address", ["#case-9", "#case-0", "#nowhere"])
def test_unknown_address_shows_the_home(visit, url, address):
    page = visit()
    page.goto(url + address)
    page.reload()
    assert_home(page)


def test_failed_cover_keeps_its_space(visit, size):
    def height(page):
        page.get_by_role("link", name="Read the case study").first.click()
        return page.get_by_role("article").locator("[data-cover]").bounding_box()["height"]

    expected = height(visit(*size))
    page = visit(*size, before=lambda p: p.route("**/covers/*", lambda r: r.abort()))
    assert height(page) == expected
    expect(page.get_by_role("article").locator("[data-cover]")).to_have_css("background-color", "rgb(20, 57, 92)")


def test_next_opens_the_other_case_study_at_the_top(visit):
    page = visit()
    open_case(page)
    next_link = page.get_by_role("link", name=re.compile("^Next"))
    expect(next_link).to_have_count(1)
    next_link.click()
    expect(title(page)).to_have_text("A portfolio built end-to-end with AI")
    assert page.evaluate("scrollY") == 0


def test_direct_case_two_address_opens_the_second_case(visit, url):
    page = visit()
    page.goto(url + "#case-2")
    expect(title(page)).to_have_text("A portfolio built end-to-end with AI")
    assert page.evaluate("scrollY") == 0


def test_case_study_does_not_scroll_sideways(visit, url):
    page = visit(320, 700)
    open_case(page)
    assert page.evaluate("document.documentElement.scrollWidth") <= 320


def test_home_stays_whole_without_javascript(visit):
    page = visit(java_script_enabled=False)
    expect(page.get_by_role("heading", name="How I work")).to_be_visible()
    expect(page.get_by_text(SUBTITLE)).to_be_hidden()


def test_back_after_a_home_link_leaves_focus_alone(visit):
    page = visit()
    page.get_by_role("link", name="See my work").click()
    top_of(page, "#work")
    open_case(page)
    page.go_back()
    assert_home(page)
    assert page.evaluate("document.activeElement.id") != "work"


def test_arriving_at_a_section_draws_no_outline_around_it(visit):
    page = visit()
    open_case(page)
    page.get_by_role("link", name="Back to main page").first.press("Enter")
    assert_home(page)
    expect(page.locator("#work")).to_have_css("outline-style", "none")


def test_mistyped_path_leads_to_the_home(visit, url):
    page = visit()
    # GitHub Pages answers any unknown path with this file.
    page.goto(url + "404.html")
    page.wait_for_url(url)
    assert_home(page)
