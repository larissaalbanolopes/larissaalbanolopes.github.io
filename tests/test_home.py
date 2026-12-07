import re

import pytest
from conftest import faded_elements
from playwright.sync_api import expect

EMAIL = "larii.albano@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/larissa-albano-lopes/"


def region(page, name):
    return page.get_by_role("region", name=name)


def test_sections_appear_in_the_order_of_the_spec(visit, size):
    page = visit(*size)
    assert page.get_by_role("heading", level=2).all_inner_texts() == [
        "Case studies",
        "How I work",
        "Where I've worked",
        "Where I've studied",
        "Why work with me",
        "Let's talk",
    ]
    highlights = region(page, "Highlights").bounding_box()
    about = region(page, "How I work").bounding_box()
    cases = region(page, "Case studies").bounding_box()
    assert highlights["y"] + highlights["height"] <= cases["y"]
    assert cases["y"] + cases["height"] <= about["y"]


def test_highlights_match_the_spec(visit, size):
    cards = region(visit(*size), "Highlights").get_by_role("listitem")
    assert [" ".join(text.split()) for text in cards.all_inner_texts()] == [
        "100% to 0 development work to launch a new brand homepage",
        "10 cross-functional teams brought together to launch a new product",
        "9+ years of experience in product discovery",
        "~5 years leading products end-to-end",
        "80% CSAT for an AI-powered solution, in the latest month",
    ]


def test_experience_runs_newest_first(visit):
    jobs = region(visit(), "Where I've worked").get_by_role("listitem").all_inner_texts()
    assert [job.split(" · ")[0] for job in jobs] == [
        "Aug 2025 to Present", "Apr 2023 to Aug 2025", "Sep 2022 to Feb 2023", "Mar 2022 to Sep 2022",
        "Mar 2021 to Mar 2022", "Jan 2020 to Mar 2021", "Sep 2018 to Jan 2020", "Jan 2018 to Sep 2018", "May 2017 to Jan 2018",
    ]


@pytest.mark.parametrize("name", ["Where I've worked", "Where I've studied"])
def test_only_the_first_point_of_a_timeline_is_sun_colored(visit, name):
    points = region(visit(), name).get_by_role("listitem").evaluate_all(
        "items => items.map(i => getComputedStyle(i, '::before').backgroundColor)"
    )
    assert points[0] == "rgb(255, 203, 82)"
    assert "rgb(255, 203, 82)" not in points[1:]


def test_every_arco_number_is_a_public_claim(visit):
    jobs = visit().locator("#experience .timeline > li").all_text_contents()
    arco = [job for job in jobs if "Arco" in job]
    assert len(arco) == 2
    for job in arco:
        story = job.split("EdTech", 1)[1]
        assert set(re.findall(r"\d[\d.,]*[%KM+]*", story.replace("H1 2025", ""))) <= {"80%", "90%", "50%", "63%"}


def test_job_descriptions_show_two_lines_and_expand(visit, size):
    page = visit(*size)
    job = page.locator(".job").first
    lead, detail = job.locator(".lead"), job.get_by_text("Shipped AI-powered grading")
    expect(detail).to_be_hidden()
    assert lead.bounding_box()["height"] <= 2 * 16 * 1.65 + 1
    job.locator("summary").click()
    expect(detail).to_be_visible()
    assert lead.evaluate("e => e.scrollHeight <= e.clientHeight + 1")
    job.locator("summary").press("Enter")
    expect(detail).to_be_hidden()


def test_about_is_one_column_without_a_video(visit, size):
    about = region(visit(*size), "How I work")
    expect(about.locator("iframe, video")).to_have_count(0)
    expect(about.get_by_role("button")).to_have_count(0)
    expect(about.get_by_role("listitem")).to_have_count(6)


def test_contact_offers_email_and_linkedin_only(visit, size):
    contact = region(visit(*size), "Let's talk")
    links = contact.get_by_role("link")
    assert links.evaluate_all("all => all.map(a => a.href)") == [f"mailto:{EMAIL}", LINKEDIN]
    expect(links.nth(1)).to_have_attribute("target", "_blank")


def test_email_address_can_be_selected_and_copied(visit, size):
    page = visit(*size)
    page.get_by_text(EMAIL, exact=True).click()
    assert page.evaluate("getSelection().toString().trim()") == EMAIL


def test_footer_shows_the_launch_year_and_city(visit):
    footer = visit().get_by_role("contentinfo")
    expect(footer).to_contain_text("© 2027 Larissa Albano Lopes")
    expect(footer).to_contain_text("São Paulo, Brazil")


def test_home_is_complete_without_javascript(visit, size):
    page = visit(*size, java_script_enabled=False)
    for heading in page.get_by_role("heading").all():
        expect(heading).to_be_visible()
    assert page.get_by_role("heading", level=2).count() == 6
    assert faded_elements(page) == 0
