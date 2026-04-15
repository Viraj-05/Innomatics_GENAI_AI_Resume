from dotenv import load_dotenv

import os


from chains.extraction_chain import extraction_chain
from chains.matching_chain import matching_chain
from chains.scoring_chain import scoring_chain
from chains.explanation_chain import explanation_chain

load_dotenv()


def read_file(path):
    with open(path, "r") as f:
        return f.read()


def run_pipeline(resume_path):

    resume = read_file(resume_path)
    job_desc = read_file("data/job_description.txt")

    print("\n--- STEP 1: EXTRACTION ---")
    extracted = extraction_chain.invoke({"resume": resume})
    print(extracted.content)

    print("\n--- STEP 2: MATCHING ---")
    matched = matching_chain.invoke({
        "resume_data": extracted.content,
        "job_description": job_desc
    })
    print(matched.content)

    print("\n--- STEP 3: SCORING ---")
    score = scoring_chain.invoke({
        "matching_data": matched.content
    })
    print(score.content)

    print("\n--- STEP 4: EXPLANATION ---")
    explanation = explanation_chain.invoke({
        "resume_data": extracted.content,
        "matching_data": matched.content,
        "score": score.content
    })
    print(explanation.content)


if __name__ == "__main__":
    print("\n===== STRONG CANDIDATE =====")
    run_pipeline("data/resume_strong.txt")

    print("\n===== AVERAGE CANDIDATE =====")
    run_pipeline("data/resume_average.txt")

    print("\n===== WEAK CANDIDATE =====")
    run_pipeline("data/resume_weak.txt")