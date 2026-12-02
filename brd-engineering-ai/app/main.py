#This is the main program. It connects the parser, OpenAI model and Pydantic schema.

import json
import sys
from pathlib import Path

from openai import OpenAI

from app.config import OPENAI_API_KEY, OPENAI_MODEL
from app.brd_parser import extract_text_from_brd
from app.brd_schema import BRDAnalysis


# Create the OpenAI client
client = OpenAI(api_key=OPENAI_API_KEY)


# JSON Schema used to constrain the model's response
BRD_JSON_SCHEMA = {
    "type": "object",
    "properties": {
        "business_objective": {"type": "string"},
        "in_scope": {
            "type": "array",
            "items": {"type": "string"}
        },
        "out_of_scope": {
            "type": "array",
            "items": {"type": "string"}
        },
        "functional_requirements": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "requirement_id": {"type": "string"},
                    "description": {"type": "string"},
                    "priority": {"type": "string"},
                    "source_text": {"type": "string"}
                },
                "required": [
                    "requirement_id",
                    "description",
                    "priority",
                    "source_text"
                ],
                "additionalProperties": False
            }
        },
        "non_functional_requirements": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "requirement_id": {"type": "string"},
                    "category": {"type": "string"},
                    "description": {"type": "string"},
                    "source_text": {"type": "string"}
                },
                "required": [
                    "requirement_id",
                    "category",
                    "description",
                    "source_text"
                ],
                "additionalProperties": False
            }
        },
        "assumptions": {
            "type": "array",
            "items": {"type": "string"}
        },
        "ambiguities": {
            "type": "array",
            "items": {"type": "string"}
        },
        "contradictions": {
            "type": "array",
            "items": {"type": "string"}
        },
        "missing_information": {
            "type": "array",
            "items": {"type": "string"}
        }
    },
    "required": [
        "business_objective",
        "in_scope",
        "out_of_scope",
        "functional_requirements",
        "non_functional_requirements",
        "assumptions",
        "ambiguities",
        "contradictions",
        "missing_information"
    ],
    "additionalProperties": False
}


def analyze_brd(brd_text: str) -> BRDAnalysis:

    instructions = """
    You are a Business Requirements Document analyst.

    Analyze only the information provided in the BRD.

    Rules:
    1. Do not invent requirements or business facts.
    2. Extract functional requirements separately from
       non-functional requirements.
    3. Assign requirement IDs such as FR-001 and NFR-001.
    4. Preserve the original source wording in source_text.
    5. Put unclear requirements in ambiguities.
    6. Put conflicting statements in contradictions.
    7. Put information that is needed but absent in
       missing_information.
    8. Do not silently resolve ambiguity or contradiction.
    9. If a category has no supported entries, return an
       empty list.
    10. If the business objective is not stated, say
        "Not explicitly stated in the BRD".
    """

    response = client.responses.create(
        model=OPENAI_MODEL,
        instructions=instructions,
        input=(
            "Analyze the following BRD document:\n\n"
            + brd_text
        ),
        text={
            "format": {
                "type": "json_schema",
                "name": "brd_analysis",
                "strict": True,
                "schema": BRD_JSON_SCHEMA
            }
        }
    )

    # Read the model's JSON response
    response_text = response.output_text

    if not response_text:
        raise ValueError("The model returned an empty response.")

    # Convert JSON text into a Python dictionary
    result_dict = json.loads(response_text)

    # Validate the dictionary using our Pydantic schema
    validated_result = BRDAnalysis.model_validate(result_dict)

    return validated_result


def main():

    # Read the BRD path from the command line
    if len(sys.argv) < 2:
        print(
            "Usage: python -m app.main input/sample_brd.txt"
        )
        return

    brd_file = sys.argv[1]

    print("\nStep 1: Reading BRD document...")

    brd_text = extract_text_from_brd(brd_file)

    print("BRD text extracted successfully.")
    print(f"Extracted characters: {len(brd_text)}")

    print("\nStep 2: Sending BRD to OpenAI...")

    analysis = analyze_brd(brd_text)

    print("BRD analysis completed successfully.")

    # Create output directory if it does not exist
    output_directory = Path("output")
    output_directory.mkdir(exist_ok=True)

    output_file = output_directory / "brd_analysis.json"

    # Save validated JSON
    output_file.write_text(
        analysis.model_dump_json(indent=4),
        encoding="utf-8"
    )

    print(f"\nStep 3: Validated output saved to: {output_file}")

    print("\nBusiness Objective:")
    print(analysis.business_objective)

    print("\nFunctional Requirements:")
    for requirement in analysis.functional_requirements:
        print(
            requirement.requirement_id,
            "-",
            requirement.description
        )

    print("\nNon-Functional Requirements:")
    for requirement in analysis.non_functional_requirements:
        print(
            requirement.requirement_id,
            "-",
            requirement.description
        )

    print("\nAmbiguities:")
    for item in analysis.ambiguities:
        print("-", item)

    print("\nContradictions:")
    for item in analysis.contradictions:
        print("-", item)

    print("\nMilestone 1 completed.")


if __name__ == "__main__":
    main()
