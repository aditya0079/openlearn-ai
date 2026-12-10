from openlearn_ai.assistant import Passage, answer_from_sources, retrieve
from openlearn_ai.rubric import Criterion, score_submission


def test_retrieve_ranks_relevant_passage():
    passages = [
        Passage("brief.md", "A campaign brief defines audience, objective, message and deliverables."),
        Passage("reflection.md", "A reflection records decisions, evidence and next steps."),
    ]
    results = retrieve("campaign audience and objective", passages)
    assert results
    assert results[0].passage.source == "brief.md"


def test_assistant_acknowledges_missing_evidence():
    response = answer_from_sources("volcanoes", [Passage("a.md", "A lesson about typography.")])
    assert "could not find relevant material" in response.lower()


def test_weighted_rubric_score():
    criteria = [
        Criterion("Research", "Uses relevant evidence", 0.4),
        Criterion("Clarity", "Communicates clearly", 0.6),
    ]
    result = score_submission(criteria, {"Research": 4, "Clarity": 3})
    assert result["score"] == 68.0


def test_rubric_rejects_missing_scores():
    criteria = [Criterion("Research", "Uses relevant evidence", 1)]
    try:
        score_submission(criteria, {})
    except ValueError as error:
        assert "Missing scores" in str(error)
    else:
        raise AssertionError("Expected missing score validation")
