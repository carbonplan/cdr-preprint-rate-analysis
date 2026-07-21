# --- dictionaries of valid responses for survey questions
import re

import pandas as pd

# [ giving shornames to columns ]
coldict = {
    "primary_field": 'What is your primary field of interest? (e.g., "Direct air capture", "Life cycle analysis", etc.)',
    "occupation": "What is your current occupation/career status?",
    "country": "In what country is your affiliated institution?",
    "using_preprints_SATP": "How do you use CDR preprints? (Select all that apply.)",
    "used_CDRXIV_SATP": "Have you used CDRXIV (a preprint server for CDR research)?",
    "authored_cdr_preprint_YN": "Have you been an author on a CDR preprint, specifically?",
    "never_authored_cdr_preprint_SATP": "If you have never been an author of a CDR preprint, tell us why not. (Select all that apply.)",
    "proportion_cdr_preprints": "What proportion of your CDR research manuscripts have been submitted to preprint servers?",
    "corresp_author_cdr_preprint_YN": "For any of your CDR preprints, were you the corresponding author and/or the submitting author?",
    "why_cdr_preprints_SATP": "Why do you choose to post CDR preprints? (Select all that apply.)",
    "picking_preprint_server_factors_SATP": "What factors influence which preprint server you submit to? (Select all that apply.)",
    "benefits_cdr_preprints_SATP": "Has your decision to post a CDR preprint helped you in any of the following ways? (Select all that apply.)",
    "concerns_cdr_preprints_SATP": "Has your decision to post a CDR preprint negatively affected you in any of the following ways? (Select all that apply.)",
    "authored_any_preprint_YN": "Have you been an author on a preprint?",
    "likely_spam": "Likely spam email domain",
    "optional_extra_comments": "Optional comments: Anything else you'd like us to know?",
}

# [ primary_field ]
# NA -- open response

# [ occupation ]
occupation_list = [
    "Technician",
    "Postdoctoral scholar",
    "Researcher (academic, industry, nonprofit, or government)",
    "Early-career principal investigator / Head of lab",
    "Mid-career principal investigator / Head of lab",
    "Senior principal investigator / Head of lab",
    "Undergraduate student",
    "Graduate student",
    "Academic support",
    "Retired scientist",
    "Software developer",
]

# [ country ]
# NA -- open response

# [ using_preprints_SATP ]
using_preprints_SATP_list = [
    "I read CDR preprints",
    "I cite CDR preprints",
    "I provide feedback/comment on CDR preprints",
    "I do not use CDR preprints",
]

# [ used_CDRXIV_SATP ]
used_CDRXIV_SATP_list = [
    "Yes, I have visited cdrxiv.org",
    "Yes, I have found/read preprints on CDRXIV",
    "Yes, I have (co-)authored work submitted work to CDRXIV",
    "No, I was aware of CDRXIV but have not used it",
    "No, I was not aware of CDRXIV",
]

# [ never_authored_cdr_preprint_SATP ]
never_authored_cdr_preprint_SATP_list = [
    "I had not heard of preprinting",
    "I am not convinced that preprints are a good idea",
    "I do not know which preprint server to use",
    "The extra effort to submit a preprint is not worth it",
    "I have not yet written a CDR research manuscript",
    "My co-author(s) does not want to post a preprint",
    "I am concerned it might limit my choice of journals for publication",
    "My current or prospective institutional affiliation and/or funding agency doesn't recognize or approve of preprints",
    "I think that posting a preprint might negatively affect my priority claim in my field of research",
    "I think that another lab will see my preprint and publish before me without citing my work",
    "I think that another lab will see my preprint and publish before me, even if they cite my preprint",
]

# [ authored_cdr_preprint_YN ]
authored_cdr_preprint_YN_list = ["Yes", "No"]

# [ proportion_cdr_preprints ]
proportion_cdr_preprints_list = [
    "All of them",
    "Most of them",
    "Some of them",
    "None of them",
]

# [ corresp_author_cdr_preprint_YN ]
corresp_author_cdr_preprint_YN_list = ["Yes", "No"]

# [ why_cdr_preprints_SATP ]
why_cdr_preprints_SATP_list = [
    "Principal/Senior investigator's recommendation",
    "Co-author's recommendation",
    "Other colleague's recommendation",
    "To make my research available to the research community sooner",
    "To stake a priority claim on my research",
    "To increase awareness of my research within the scientific community",
    "To increase awareness of my research among users of social media",
    "To receive feedback",
    "To cite my research in a grant proposal",
    "To cite my research progress in an application for a new job",
    "To cite my research progress in a tenure application",
    "To comply with a funding agency's open access/preprint policy",
    "Because immediately sharing research benefits the scientific enterprise",
]

# [ picking_preprint_server_factors_SATP ]
picking_preprint_server_factors_SATP_list = [
    "Ease/speed of submission",
    "Availability of partnered journals for server-to-journal transfer of my manuscript",
    "Ability to submit to the preprint server during submission to a journal",
    "The server has a scope best suited to my manuscript",
    "Knowing that my preprint will be posted on social media automatically",
    "Greater attention for my manuscript",
    "I support the server's mission and/or values",
    "The preprint server is not-for-profit",
    "The preprint server is not tied to a specific journal publisher",
    "Because it was the first preprint server I used",
    "I was not aware of other preprint servers",
]

# [ benefits_cdr_preprints_SATP ]
benefits_cdr_preprints_SATP_list = [
    "It increased awareness of my research",
    "It helped me improve my manuscript after receiving feedback",
    "It helped me progress in my field of research",
    "It helped me enter a new field of research",
    "It helped me meet colleagues already in my field",
    "It helped me receive a job offer",
    "It helped me attain tenure",
    "It helped me receive a grant",
    "It helped me receive a conference, meeting, or seminar invitation",
    "It helped stake a priority claim for my research",
    "It helped initiate new collaborations",
    "It didn't help me in any way",
]

# [ concerns_cdr_preprints_SATP ]
concerns_cdr_preprints_SATP_list = [
    "It limited my choice of journal for publication",
    "I believe that it prevented me from publishing in my journal of choice because another lab/research group published before me",
    "It affected my priority claim to the research",
    "It has not negatively affected me in any way",
]

# [ authored_any_preprint_YN ]
authored_any_preprint_YN_list = ["Yes", "No"]


# -------------------------------------
# special functions
# --- function to add "OTHER:" prefix to non-standard entries for radio selection questions
def add_other(entry_column, valid_list, df):
    tmpdf = df.copy()
    # identify non-standard entries
    mask = ~tmpdf[entry_column].isin(valid_list)
    tmpdf.loc[mask, entry_column] = "OTHER: " + tmpdf.loc[mask, entry_column].astype(
        str
    )
    # return result
    return tmpdf.copy()


# --- function to add "OTHER:" prefix to non-standard entries for checkbox selection questions
def add_other_checkbox(entry_column, valid_list, df):
    tmpdf = df.copy()
    # explode the column into multiple rows
    exploded = tmpdf[entry_column].str.split(", ").explode()
    # identify non-standard entries
    mask = (
        exploded.notna()
        & ~exploded.isin(valid_list)
        & ~exploded.str.startswith("OTHER:", na=False)
    )
    # add "OTHER:" prefix to non-standard entries
    exploded.loc[mask] = "OTHER: " + exploded.loc[mask].astype(str)
    # re-aggregate back into original dataframe structure
    df_updated = exploded.groupby(exploded.index).apply(lambda x: ", ".join(x.dropna()))
    tmpdf[entry_column] = df_updated
    # return result
    return tmpdf.copy()


def fix_separator(series, valid_list, new_sep=";"):
    """
    Replace comma-separated entries with a new separator,
    keeping valid entries intact, even if they contain commas.
    """

    # Escape any regex-special characters in the valid entries
    escaped_entries = [re.escape(e) for e in valid_list]

    # Join entries into a regex pattern
    pattern = "|".join(escaped_entries)

    def replace_commas(cell):
        if pd.isna(cell):
            return cell

        # Find all valid entries in the string
        matches = re.findall(pattern, cell)

        # Return them joined by the new separator
        return new_sep.join(matches)

    return series.apply(replace_commas)


def melt_question(df, question_col, respondent_col=None, collapse_other=False):
    df_long = df.copy()
    # Split using regex for '|| ' and handle NaN
    df_long[question_col] = (
        df_long[question_col].fillna("").astype(str).str.split(r"\|\|\s*")
    )
    df_long = df_long.explode(question_col)
    # Strip whitespace
    df_long[question_col] = df_long[question_col].str.strip()
    # Drop empty strings
    df_long = df_long[df_long[question_col] != ""]

    # Optionally collapse "OTHER: " entries
    if collapse_other:
        mask_other = df_long[question_col].str.startswith("OTHER:", na=False)
        df_long.loc[mask_other, question_col] = "OTHER"

    if respondent_col:
        return df_long[[respondent_col, question_col]].rename(
            columns={question_col: "option"}
        )
    else:
        return df_long[[question_col]].rename(columns={question_col: "option"})
