from app.domain.clinic_branch_domain import ClinicBranch
from app.utils.query_loader import load_queries
from app.core.database import execute, query, query_all

queries = load_queries()


# ================= CREATE BRANCH =================

async def create_branch(branch: ClinicBranch):

    await execute(
        queries["clinic_branch"]["create_branch"],
        [
            branch.id,
            branch.clinic_id,
            branch.branch_code,
            branch.branch_name,
            branch.email,
            branch.mobile,
            branch.address_line1,
            branch.address_line2,
            branch.city,
            branch.state,
            branch.country,
            branch.pincode,
            branch.is_main_branch,
            branch.is_deleted,
            branch.status,
        ],
    )

    return {
        "id": branch.id,
        "branch_code": branch.branch_code,
        "branch_name": branch.branch_name,
    }


# ================= GET BRANCH BY ID =================

async def get_branch_by_id(branch_id: str):

    return await query(
        queries["clinic_branch"]["get_by_id"],
        [branch_id],
    )


# ================= GET BRANCH BY CODE =================

async def get_branch_by_code(branch_code: str):

    return await query(
        queries["clinic_branch"]["get_by_code"],
        [branch_code],
    )


# ================= GET BRANCHES BY CLINIC =================

async def get_branches_by_clinic(clinic_id: str):

    return await query_all(
        queries["clinic_branch"]["get_by_clinic"],
        [clinic_id],
    )


# ================= GET ALL BRANCHES =================

async def get_all_branches():

    return await query_all(
        queries["clinic_branch"]["get_all"]
    )


# ================= UPDATE BRANCH =================

async def update_branch(
    branch_id: str,
    branch: ClinicBranch,
):

    await execute(
        queries["clinic_branch"]["update_branch"],
        [
            branch.clinic_id,
            branch.branch_code,
            branch.branch_name,
            branch.email,
            branch.mobile,
            branch.address_line1,
            branch.address_line2,
            branch.city,
            branch.state,
            branch.country,
            branch.pincode,
            branch.is_main_branch,
            branch.status,
            branch_id,
        ],
    )

    return True


# ================= DELETE BRANCH =================

async def delete_branch(branch_id: str):

    await execute(
        queries["clinic_branch"]["soft_delete_branch"],
        [branch_id],
    )

    return True