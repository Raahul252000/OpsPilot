from pydantic import BaseModel, Field


class InvestigationPlan(BaseModel):
    log_keywords: list[str] = Field(
        description=(
            "Relevant technical keywords and phrases "
            "to search for in the application's logs."
        )
    )

