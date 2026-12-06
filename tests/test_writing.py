import re

import pytest
from writing import problems


@pytest.mark.parametrize("text", ["AI — and people", "2020 – 2022", "Saiba mais", "Formação", "Hello você"])
def test_check_catches_writing_the_spec_forbids(text):
    assert problems(text)


@pytest.mark.parametrize("text", ["Aug 2025 to Present", "São Paulo, Brazil", "Grading for ENEM at Arco Educação", "end-to-end"])
def test_check_allows_correct_writing(text):
    assert problems(text) == []


def test_site_text_follows_the_writing_rules(visit, size):
    page = visit(*size)
    text = page.evaluate(
        """() => [document.title, document.body.textContent,
             ...[...document.querySelectorAll('[alt],[aria-label],[title],meta[content]')]
               .flatMap(e => ['alt','aria-label','title','content'].map(a => e.getAttribute(a) || ''))
           ].join('\\n')"""
    )
    assert problems(text) == []


def test_site_has_no_phone_number_or_draft_mark(visit, size):
    page = visit(*size)
    assert not re.search(r"tel:|\+\s?55|coming soon|To add:|Draft:", page.content())
    local_number = r"\(?\b\d{2}\)?[ .-]?9?\d{4}[ .-]?\d{4}\b"
    assert not re.search(local_number, page.locator("body").inner_text())
