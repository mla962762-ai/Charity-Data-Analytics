from datetime import date, timedelta
import os
import csv
import random
from faker import Faker
# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

fake = Faker("en_US")

Faker.seed(42)
random.seed(42)

REFERENCE_DATE = date(2025, 10, 31)
START_DATE = date(2024, 1, 1)

OUTPUT_FOLDER = r"D:\Merqah_Project\Generated_Data"
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

os.makedirs(OUTPUT_FOLDER, exist_ok=True)


# ==========================================
# 2. GOVERNORATES DATA
# ==========================================

governorates = [
    ("G001", "Cairo", "Greater Cairo"),
    ("G002", "Giza", "Greater Cairo"),
    ("G003", "Qalyubia", "Greater Cairo"),
    ("G004", "Alexandria", "Lower Egypt"),
    ("G005", "Beheira", "Lower Egypt"),
    ("G006", "Kafr El Sheikh", "Lower Egypt"),
    ("G007", "Gharbia", "Lower Egypt"),
    ("G008", "Monufia", "Lower Egypt"),
    ("G009", "Dakahlia", "Lower Egypt"),
    ("G010", "Damietta", "Lower Egypt"),
    ("G011", "Sharqia", "Lower Egypt"),
    ("G012", "Port Said", "Canal & Sinai"),
    ("G013", "Ismailia", "Canal & Sinai"),
    ("G014", "Suez", "Canal & Sinai"),
    ("G015", "North Sinai", "Canal & Sinai"),
    ("G016", "South Sinai", "Canal & Sinai"),
    ("G017", "Fayoum", "Upper Egypt"),
    ("G018", "Beni Suef", "Upper Egypt"),
    ("G019", "Minya", "Upper Egypt"),
    ("G020", "Assiut", "Upper Egypt")
]

governorate_columns = [
    "Governorate_ID",
    "Governorate_Name",
    "Region"
]


# ==========================================
# 3. PROGRAMS DATA
# ==========================================

programs = [
    ("P001", "Food Baskets", "Relief & Food", "Food Assistance"),
    ("P002", "Daily Meals", "Relief & Food", "Food Assistance"),
    ("P003", "Meat Distribution", "Relief & Food", "Meat Assistance"),
    ("P004", "Sacrificial Meat", "Relief & Food", "Meat Assistance"),

    ("P005", "Home Reconstruction", "Reconstruction & Water", "Reconstruction"),
    ("P006", "Roof Maintenance", "Reconstruction & Water", "Maintenance"),
    ("P007", "Water Connections", "Reconstruction & Water", "Water Services"),
    ("P008", "Desalination Stations", "Reconstruction & Water", "Water Services"),

    ("P009", "School Support", "Education", "Educational Support"),
    ("P010", "Student Sponsorship", "Education", "Educational Support"),
    ("P011", "Quran Education", "Education", "Religious Education"),

    ("P012", "Orphan Sponsorship", "Continuous Support", "Social Support"),
    ("P013", "Family Support", "Continuous Support", "Social Support"),
    ("P014", "Patient Assistance", "Continuous Support", "Medical Support"),
    ("P015", "Zakat", "Continuous Support", "Financial Support"),

    ("P016", "General Donations", "Continuous Support", "General Support"),
    ("P017", "Volunteering & Logistics", "Volunteering & Logistics", "Operational Support")
]

program_columns = [
    "Program_ID",
    "Program_Name",
    "Main_Category",
    "Subcategory",
    "Program_Status"
]

programs_data = [
    (*program, "Active")
    for program in programs
]


# ==========================================
# 4. CSV EXPORT FUNCTION
# ==========================================

def export_to_csv(data, columns, filename):

    file_path = os.path.join(OUTPUT_FOLDER, filename)

    with open(file_path, mode="w", newline="", encoding="utf-8-sig") as file:

        writer = csv.writer(file)

        writer.writerow(columns)

        writer.writerows(data)

    print(f"{filename} exported successfully. Rows: {len(data)}")


# ==========================================
# 5. EXPORT MASTER DATA
# ==========================================

export_to_csv(
    governorates,
    governorate_columns,
    "Governorates.csv"
)

export_to_csv(
    programs_data,
    program_columns,
    "Programs.csv"
)


# ==========================================
# 6. EXECUTION SUMMARY
# ==========================================

print("\nData Simulation Completed Successfully!")

print("Reference Date:", REFERENCE_DATE)

print("Output Folder:", OUTPUT_FOLDER)




# ==========================================
# 7. DONORS DATA GENERATION
# ==========================================

donors = []

donor_types = ["Individual", "Corporate"]

donor_categories = [
    "Regular",
    "Occasional",
    "Major"
]

governorate_ids = [
    governorate[0]
    for governorate in governorates
]

for i in range(1, 301):

    # Generate donor type
    donor_type = random.choices(
        donor_types,
        weights=[85, 15]
    )[0]

    # Generate donor name based on type
    if donor_type == "Individual":
        donor_name = fake.name()
    else:
        donor_name = fake.company()

    # Generate donor category
    if donor_type == "Corporate":
        donor_category = random.choices(
            donor_categories,
            weights=[30, 30, 40]
        )[0]
    else:
        donor_category = random.choices(
            donor_categories,
            weights=[35, 50, 15]
        )[0]

    # Generate registration date
    registration_date = fake.date_between(
        start_date=START_DATE,
        end_date=REFERENCE_DATE
    )

    # Assign governorate
    governorate_id = random.choice(governorate_ids)

    donor = [
        f"D{i:03}",
        donor_name,
        donor_type,
        donor_category,
        governorate_id,
        registration_date
    ]

    donors.append(donor)


# ==========================================
# 8. DONORS CSV EXPORT
# ==========================================

donor_columns = [
    "Donor_ID",
    "Donor_Name",
    "Donor_Type",
    "Donor_Category",
    "Governorate_ID",
    "Registration_Date"
]

export_to_csv(
    donors,
    donor_columns,
    "Donors.csv"
)


# ==========================================
# 9. DONORS SUMMARY
# ==========================================

print("\nDONORS SUMMARY")
print("--------------------------")

print("Total Donors:", len(donors))

print(
    "Individual Donors:",
    sum(1 for donor in donors if donor[2] == "Individual")
)

print(
    "Corporate Donors:",
    sum(1 for donor in donors if donor[2] == "Corporate")
)

print(
    "Regular Donors:",
    sum(1 for donor in donors if donor[3] == "Regular")
)

print(
    "Occasional Donors:",
    sum(1 for donor in donors if donor[3] == "Occasional")
)

print(
    "Major Donors:",
    sum(1 for donor in donors if donor[3] == "Major")
)



# ==========================================
# 10. BENEFICIARIES DATA GENERATION
# ==========================================

beneficiaries = []

priority_levels = [
    "High",
    "Medium",
    "Low"
]

beneficiary_statuses = [
    "Active",
    "Inactive"
]

for i in range(1, 501):

    # Generate household name
    household_name = fake.last_name() + " Family"

    # Assign governorate
    governorate_id = random.choice(governorate_ids)

    # Generate registration date
    registration_date = fake.date_between(
        start_date=START_DATE,
        end_date=REFERENCE_DATE
    )

    # Generate family size
    family_size = random.choices(
        [1, 2, 3, 4, 5, 6, 7, 8],
        weights=[3, 7, 15, 25, 25, 15, 7, 3]
    )[0]

    # Generate monthly income
    monthly_income = random.choices(
        [1500, 2500, 3500, 4500, 6000, 8000, 10000],
        weights=[10, 20, 25, 20, 15, 7, 3]
    )[0]

    # Generate priority level
    priority_level = random.choices(
        priority_levels,
        weights=[40, 40, 20]
    )[0]

    # Generate beneficiary status
    beneficiary_status = random.choices(
        beneficiary_statuses,
        weights=[90, 10]
    )[0]

    beneficiary = [
        f"B{i:03}",
        household_name,
        governorate_id,
        registration_date,
        family_size,
        monthly_income,
        priority_level,
        beneficiary_status
    ]

    beneficiaries.append(beneficiary)


# ==========================================
# 11. BENEFICIARIES CSV EXPORT
# ==========================================

beneficiary_columns = [
    "Beneficiary_ID",
    "Household_Name",
    "Governorate_ID",
    "Registration_Date",
    "Family_Size",
    "Monthly_Income",
    "Priority_Level",
    "Beneficiary_Status"
]

export_to_csv(
    beneficiaries,
    beneficiary_columns,
    "Beneficiaries.csv"
)


# ==========================================
# 12. BENEFICIARIES SUMMARY
# ==========================================

print("\nBENEFICIARIES SUMMARY")
print("--------------------------")

print("Total Families:", len(beneficiaries))

print(
    "Active Families:",
    sum(1 for b in beneficiaries if b[7] == "Active")
)

print(
    "Inactive Families:",
    sum(1 for b in beneficiaries if b[7] == "Inactive")
)

print(
    "Total Individuals:",
    sum(b[4] for b in beneficiaries)
)

print(
    "High Priority Families:",
    sum(1 for b in beneficiaries if b[6] == "High")
)

print(
    "Average Family Size:",
    round(sum(b[4] for b in beneficiaries) / len(beneficiaries), 2)
)



# ==========================================
# 13. VOLUNTEERS DATA GENERATION
# ==========================================

volunteers = []

volunteer_roles = [
    "Food Distribution",
    "Medical Support",
    "Education Support",
    "Logistics",
    "Field Coordinator",
    "Administrative Support",
    "Construction Support"
]

volunteer_statuses = [
    "Active",
    "Inactive"
]

for i in range(1, 151):

    # Generate volunteer name
    volunteer_name = fake.name()

    # Assign governorate
    governorate_id = random.choice(governorate_ids)

    # Generate joining date
    join_date = fake.date_between(
        start_date=START_DATE,
        end_date=REFERENCE_DATE
    )

    # Generate volunteer role
    volunteer_role = random.choice(volunteer_roles)

    # Generate volunteer status
    volunteer_status = random.choices(
        volunteer_statuses,
        weights=[85, 15]
    )[0]

    volunteer = [
        f"V{i:03}",
        volunteer_name,
        governorate_id,
        join_date,
        volunteer_role,
        volunteer_status
    ]

    volunteers.append(volunteer)


# ==========================================
# 14. VOLUNTEERS CSV EXPORT
# ==========================================

volunteer_columns = [
    "Volunteer_ID",
    "Volunteer_Name",
    "Governorate_ID",
    "Join_Date",
    "Volunteer_Role",
    "Volunteer_Status"
]

export_to_csv(
    volunteers,
    volunteer_columns,
    "Volunteers.csv"
)


# ==========================================
# 15. VOLUNTEERS SUMMARY
# ==========================================

print("\nVOLUNTEERS SUMMARY")
print("--------------------------")

print("Total Volunteers:", len(volunteers))

print(
    "Active Volunteers:",
    sum(1 for v in volunteers if v[5] == "Active")
)

print(
    "Inactive Volunteers:",
    sum(1 for v in volunteers if v[5] == "Inactive")
)

print("\nVolunteers by Role:")

for role in volunteer_roles:

    count = sum(
        1 for v in volunteers
        if v[4] == role
    )

    print(f"{role}: {count}")


# ==========================================
# 16. DONATIONS DATA GENERATION
# ==========================================

donations = []

payment_channels = [
    "Cash",
    "Bank Transfer",
    "Credit Card",
    "Debit Card",
    "Mobile Wallet",
    "Online Payment"
]

transaction_statuses = [
    "Received",
    "Pending",
    "Failed",
    "Cancelled"
]

donation_types = [
    "Restricted",
    "Unrestricted"
]

# Get existing donor IDs and registration dates
donor_records = donors

# Get existing program IDs
program_ids = [
    program[0]
    for program in programs
]

for i in range(1, 601):

    # Select an existing donor
    selected_donor = random.choice(donor_records)

    donor_id = selected_donor[0]
    donor_registration_date = selected_donor[5]

    # Donation date must be after donor registration
    donation_date = fake.date_between(
        start_date=donor_registration_date,
        end_date=REFERENCE_DATE
    )

    # Generate donation amount
    donation_amount = random.choices(
        [100, 200, 300, 500, 1000, 2000, 5000, 10000],
        weights=[10, 15, 15, 20, 18, 12, 7, 3]
    )[0]

    # Generate donation type
    donation_type = random.choice(donation_types)

    # Restricted donations must specify a program
    if donation_type == "Restricted":
        restriction_program_id = random.choice(program_ids)
    else:
        restriction_program_id = None

    # Generate payment channel
    payment_channel = random.choice(payment_channels)

    # Generate transaction status
    transaction_status = random.choices(
        transaction_statuses,
        weights=[88, 5, 4, 3]
    )[0]

    donation = [
        f"DN{i:04}",
        donor_id,
        donation_date,
        donation_amount,
        donation_type,
        payment_channel,
        restriction_program_id,
        transaction_status
    ]

    donations.append(donation)


# ==========================================
# 17. DONATIONS CSV EXPORT
# ==========================================

donation_columns = [
    "Donation_ID",
    "Donor_ID",
    "Donation_Date",
    "Donation_Amount",
    "Donation_Type",
    "Payment_Channel",
    "Restriction_Program_ID",
    "Transaction_Status"
]

export_to_csv(
    donations,
    donation_columns,
    "Donations.csv"
)


# ==========================================
# 18. DONATIONS SUMMARY
# ==========================================

print("\nDONATIONS SUMMARY")
print("--------------------------")

print("Total Donations:", len(donations))

print(
    "Total Donation Amount:",
    sum(d[3] for d in donations),
    "EGP"
)

print("\nTransaction Status:")

for status in transaction_statuses:

    count = sum(
        1 for d in donations
        if d[7] == status
    )

    print(f"{status}: {count}")


print("\nDonation Types:")

for donation_type in donation_types:

    count = sum(
        1 for d in donations
        if d[4] == donation_type
    )

    print(f"{donation_type}: {count}")


print("\nPayment Channels:")

for channel in payment_channels:

    count = sum(
        1 for d in donations
        if d[5] == channel
    )

    print(f"{channel}: {count}")



# ==================================================
# 19. FINANCIAL DATA GENERATION
# ==================================================

# Exclude Volunteering & Logistics from direct
# donation allocation and beneficiary projects.

eligible_program_ids = [
    p[0] for p in programs
    if p[0] != "P017"
]


# ==================================================
# A. PROJECTS GENERATION
# ==================================================

projects = []

project_statuses = [
    "Planned",
    "In Progress",
    "Completed",
    "On Hold"
]

project_names = [
    "Food Assistance Project",
    "Home Reconstruction Project",
    "Clean Water Project",
    "School Support Project",
    "Orphan Sponsorship Project",
    "Medical Assistance Project",
    "Family Support Project",
    "Community Development Project"
]

for i in range(1, 101):

    program_id = random.choice(eligible_program_ids)
    governorate_id = random.choice(governorate_ids)

    project_start = fake.date_between(
        start_date=START_DATE,
        end_date=REFERENCE_DATE
    )

    planned_end = project_start + timedelta(
        days=random.randint(30, 180)
    )

    project_status = random.choices(
        project_statuses,
        weights=[15, 45, 30, 10]
    )[0]

    if project_status == "Planned":
        actual_start = None
        actual_end = None
        completion = 0

    elif project_status == "Completed":
        actual_start = project_start
        actual_end = fake.date_between(
            start_date=project_start,
            end_date=REFERENCE_DATE
        )
        completion = 100

    else:
        actual_start = project_start
        actual_end = None
        completion = random.randint(10, 90)

    project = [
        f"PRJ{i:03}",
        program_id,
        governorate_id,
        random.choice(project_names),
        project_start,
        planned_end,
        actual_start,
        actual_end,
        random.randint(20000, 500000),
        completion,
        project_status
    ]

    projects.append(project)


project_columns = [
    "Project_ID",
    "Program_ID",
    "Governorate_ID",
    "Project_Name",
    "Planned_Start_Date",
    "Planned_End_Date",
    "Actual_Start_Date",
    "Actual_End_Date",
    "Project_Budget",
    "Completion_Percentage",
    "Project_Status"
]

export_to_csv(
    projects,
    project_columns,
    "Projects.csv"
)


# ==================================================
# B. DONATION ALLOCATIONS GENERATION
# ==================================================

donation_allocations = []

allocation_id = 1

for donation in donations:

    donation_id = donation[0]
    donation_date = donation[2]
    donation_amount = donation[3]
    donation_type = donation[4]
    restriction_program_id = donation[6]
    transaction_status = donation[7]

    # Only received donations can be allocated.
    if transaction_status != "Received":
        continue

    if donation_type == "Restricted":

        # Restricted donation goes to its specified program only.
        selected_programs = [restriction_program_id]

        total_allocated = random.randint(
            int(donation_amount * 0.70),
            donation_amount
        )

    else:

        # Unrestricted donation can support multiple programs.
        number_of_allocations = random.choices(
            [1, 2, 3],
            weights=[30, 60, 10]
        )[0]

        selected_programs = random.sample(
            eligible_program_ids,
            number_of_allocations
        )

        total_allocated = random.randint(
            int(donation_amount * 0.60),
            donation_amount
        )

    number_of_allocations = len(selected_programs)

    base_amount = total_allocated // number_of_allocations
    remainder = total_allocated % number_of_allocations

    for index, program_id in enumerate(selected_programs):

        allocated_amount = base_amount

        if index == 0:
            allocated_amount += remainder

        allocation_date = fake.date_between(
            start_date=donation_date,
            end_date=REFERENCE_DATE
        )

        allocation = [
            f"AL{allocation_id:04}",
            donation_id,
            program_id,
            allocated_amount,
            allocation_date
        ]

        donation_allocations.append(allocation)
        allocation_id += 1


allocation_columns = [
    "Allocation_ID",
    "Donation_ID",
    "Program_ID",
    "Allocated_Amount",
    "Allocation_Date"
]

export_to_csv(
    donation_allocations,
    allocation_columns,
    "Donation_Allocations.csv"
)


# ==================================================
# C. EXPENSES GENERATION
# ==================================================

expenses = []

expense_types = [
    "Administrative",
    "Program",
    "Operational"
]

expense_categories = [
    "Salaries",
    "Transportation",
    "Food Supplies",
    "Medical Supplies",
    "Construction Materials",
    "Educational Materials",
    "Utilities",
    "Maintenance",
    "Logistics",
    "Equipment"
]

approval_statuses = [
    "Approved",
    "Pending",
    "Rejected"
]

# Projects that have actually started.
started_projects = [
    p for p in projects
    if p[6] is not None
]

for i in range(1, 301):

    expense_type = random.choices(
        expense_types,
        weights=[20, 60, 20]
    )[0]

    expense_category = random.choice(expense_categories)

    approval_status = random.choices(
        approval_statuses,
        weights=[85, 10, 5]
    )[0]

    if expense_type == "Administrative":

        # General administrative expenses.
        program_id = None
        project_id = None

        expense_date = fake.date_between(
            start_date=START_DATE,
            end_date=REFERENCE_DATE
        )

    else:

        # Program and operational expenses
        # must match the selected project's program.
        selected_project = random.choice(started_projects)

        project_id = selected_project[0]
        program_id = selected_project[1]

        expense_date = fake.date_between(
            start_date=selected_project[6],
            end_date=REFERENCE_DATE
        )

    expense_amount = random.randint(500, 50000)

    expense_description = (
        f"{expense_category} expense for "
        f"{expense_type.lower()} activities"
    )

    expense = [
        f"EX{i:04}",
        program_id,
        project_id,
        expense_date,
        expense_type,
        expense_category,
        expense_amount,
        approval_status,
        expense_description
    ]

    expenses.append(expense)


expense_columns = [
    "Expense_ID",
    "Program_ID",
    "Project_ID",
    "Expense_Date",
    "Expense_Type",
    "Expense_Category",
    "Expense_Amount",
    "Approval_Status",
    "Expense_Description"
]

export_to_csv(
    expenses,
    expense_columns,
    "Expenses.csv"
)


# ==================================================
# 20. FINANCIAL DATA SUMMARY
# ==================================================

print("\nFINANCIAL DATA SUMMARY")
print("=" * 40)

print("Projects:", len(projects))
print("Donation Allocations:", len(donation_allocations))
print("Expenses:", len(expenses))

print(
    "Total Allocated Amount:",
    sum(a[3] for a in donation_allocations),
    "EGP"
)

print(
    "Total Expenses:",
    sum(e[6] for e in expenses),
    "EGP"
)

print("\nProjects by Status:")

for status in project_statuses:
    count = sum(
        1 for p in projects
        if p[10] == status
    )
    print(f"{status}: {count}")

print("\nExpenses by Approval Status:")

for status in approval_statuses:
    count = sum(
        1 for e in expenses
        if e[7] == status
    )
    print(f"{status}: {count}")

print("\nFinancial Data Generation Completed!")



# ==========================================
# 10. Distributions
# ==========================================

aid_mapping = {
    "P001": ("Food Basket", "Basket"),
    "P002": ("Daily Meals", "Meal"),
    "P003": ("Meat Assistance", "KG"),
    "P004": ("Sacrificial Meat", "KG"),
    "P005": ("Home Reconstruction", "Service"),
    "P006": ("Roof Maintenance", "Service"),
    "P007": ("Water Connection", "Connection"),
    "P008": ("Water Services", "Service"),
    "P009": ("School Supplies", "Kit"),
    "P010": ("Student Support", "Student"),
    "P011": ("Quran Education", "Student"),
    "P012": ("Orphan Support", "Month"),
    "P013": ("Family Support", "Package"),
    "P014": ("Medical Assistance", "Case"),
    "P015": ("Financial Assistance", "EGP"),
    "P016": ("General Assistance", "Package")
}

distribution_statuses = [
    "Requested", "Approved", "In Preparation",
    "Delivered", "Cancelled"
]

distribution_weights = [10, 12, 13, 55, 10]

distributions = []

# نختار الأسر النشطة التي تاريخ تسجيلها يسمح بإنشاء تواريخ منطقية
distributions = []
active_beneficiaries = [b for b in beneficiaries if b[7] == "Active"]
# نختار الأسر النشطة التي تاريخ تسجيلها يسمح بإنشاء تواريخ منطقية #
eligible_beneficiaries = [
    b
    for b in active_beneficiaries
    if b[3] <= REFERENCE_DATE - timedelta(days=9)
]  #[cite: 13]
for i in range(1, 701):

    # 1. تحديد حالة التوزيع
    status = random.choices(
        distribution_statuses,
        weights=distribution_weights
    )[0]

    # 2. اختيار المستفيد
    if status == "Delivered":
        delivered_beneficiaries = [
            b for b in eligible_beneficiaries
            if b[3] <= REFERENCE_DATE - timedelta(days=20)
        ]
        beneficiary = random.choice(delivered_beneficiaries)
    else:
        beneficiary = random.choice(eligible_beneficiaries)

    beneficiary_id = beneficiary[0]
    governorate_id = beneficiary[2]
    registration_date = beneficiary[3]

    # 3. تحديد البرنامج ونوع المساعدة
    program_id = random.choice(list(aid_mapping.keys()))
    aid_type, unit = aid_mapping[program_id]

    # 4. إنشاء التواريخ
    latest_request_date = REFERENCE_DATE - timedelta(days=9)

    request_date = fake.date_between(
        start_date=registration_date,
        end_date=latest_request_date
    )

    sla_days = random.randint(3, 14)
    expected_delivery_date = request_date + timedelta(days=sla_days)

    approval_date = None
    preparation_date = None
    distribution_date = None

    if status in ["Approved", "In Preparation", "Delivered"]:
        approval_date = request_date + timedelta(
            days=random.randint(0, 3)
        )

    if status in ["In Preparation", "Delivered"]:
        preparation_date = approval_date + timedelta(
            days=random.randint(0, 3)
        )

    if status == "Delivered":
        distribution_date = fake.date_between(
            start_date=preparation_date,
            end_date=REFERENCE_DATE
        )

    # 5. تحديد الكمية والقيمة التقديرية
    if unit == "EGP":
        quantity = random.choice([500, 1000, 1500, 2000, 3000])
        estimated_value = quantity

    elif unit == "Service":
        quantity = 1
        estimated_value = random.randint(3000, 30000)

    elif unit == "Connection":
        quantity = 1
        estimated_value = random.randint(2000, 10000)

    elif unit == "Student":
        quantity = 1
        estimated_value = random.randint(500, 3000)

    elif unit == "Case":
        quantity = 1
        estimated_value = random.randint(500, 15000)

    elif unit == "Month":
        quantity = random.randint(1, 3)
        estimated_value = quantity * random.randint(1000, 2500)

    elif unit == "Meal":
        quantity = random.randint(1, 5)
        estimated_value = quantity * random.randint(40, 100)

    elif unit == "KG":
        quantity = random.randint(2, 20)
        estimated_value = quantity * random.randint(150, 350)

    else:
        quantity = random.randint(1, 5)
        estimated_value = quantity * random.randint(300, 1500)

    # 6. ربط التوزيع بمشروع مناسب إن وجد
    matching_projects = [
        p for p in projects
        if p[1] == program_id
        and p[2] == governorate_id
        and p[6] is not None
        and p[6] <= request_date
    ]

    project_id = (
        random.choice(matching_projects)[0]
        if matching_projects else None
    )

    # 7. إضافة السجل
    distributions.append([
        f"DIST{i:04d}",
        beneficiary_id,
        program_id,
        project_id,
        request_date,
        approval_date,
        preparation_date,
        distribution_date,
        expected_delivery_date,
        aid_type,
        quantity,
        unit,
        estimated_value,
        status
    ])

# 8. حفظ البيانات في CSV
distribution_headers = [
    "Distribution_ID",
    "Beneficiary_ID",
    "Program_ID",
    "Project_ID",
    "Request_Date",
    "Approval_Date",
    "Preparation_Date",
    "Distribution_Date",
    "Expected_Delivery_Date",
    "Aid_Type",
    "Quantity",
    "Unit",
    "Estimated_Value",
    "Distribution_Status"
]

with open(
    os.path.join(OUTPUT_FOLDER, "Distributions.csv"),
    "w",
    newline="",
    encoding="utf-8"
) as file:
    writer = csv.writer(file)
    writer.writerow(distribution_headers)
    writer.writerows(distributions)

print(f"Distributions generated: {len(distributions)}")


# ==========================================
# 11. Volunteer Activities
# ==========================================

volunteer_activities = []

attendance_statuses = ["Present", "Absent", "Excused"]
attendance_weights = [85, 10, 5]

for i in range(1, 401):

    volunteer = random.choice(volunteers)

    volunteer_id = volunteer[0]
    join_date = volunteer[2]

    program_id = random.choice(eligible_program_ids)

safe_join_date = join_date if isinstance(join_date, date) else START_DATE
activity_date = fake.date_between(
    start_date=min(safe_join_date, REFERENCE_DATE),
    end_date=REFERENCE_DATE,
)

attendance_status = random.choices(
        attendance_statuses,
        weights=attendance_weights
    )[0]

hours_worked = (
        random.randint(2, 10)
        if attendance_status == "Present"
        else 0
    )

atching_projects = [
        p for p in projects
        if p[1] == program_id
        and p[6] is not None
        and p[6] <= activity_date
    ]

project_id = (
        random.choice(matching_projects)[0]
        if matching_projects else None
    )

volunteer_activities.append([
        f"VA{i:04d}",
        volunteer_id,
        program_id,
        project_id,
        activity_date,
        hours_worked,
        attendance_status
    ])

volunteer_activity_headers = [
    "Activity_ID",
    "Volunteer_ID",
    "Program_ID",
    "Project_ID",
    "Activity_Date",
    "Hours_Worked",
    "Attendance_Status"
]

with open(
    os.path.join(OUTPUT_FOLDER, "Volunteer_Activities.csv"),
    "w",
    newline="",
    encoding="utf-8"
) as file:
    writer = csv.writer(file)
    writer.writerow(volunteer_activity_headers)
    writer.writerows(volunteer_activities)

print(f"Volunteer Activities generated: {len(volunteer_activities)}")
