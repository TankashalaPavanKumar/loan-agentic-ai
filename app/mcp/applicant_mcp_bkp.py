from fastmcp import FastMCP

mcp = FastMCP("ApplicantProfileServer")

# Simulated applicant repository

CUSTOMER_DB = {
    "A1001": {
        "past_loans": 2,
        "defaults": 0,
        "repayment_rating": "GOOD"
    },

    "A1002": {
        "past_loans": 5,
        "defaults": 2,
        "repayment_rating": "POOR"
    },

    "A1003": {
        "past_loans": 1,
        "defaults": 0,
        "repayment_rating": "AVERAGE"
    }
}


@mcp.tool()
def get_applicant_history(
    applicant_id: str
    ):

    return CUSTOMER_DB.get(
        {
    "past_loans": 2,
    "defaults": 0,
    "repayment_rating": "NEW_CUSTOMER"
        }
    )


if __name__ == "__main__":
    mcp.run()