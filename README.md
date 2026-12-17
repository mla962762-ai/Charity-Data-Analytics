# Charity Data Analytics Project

## Project Overview
This project simulates the data environment of a charitable organization to analyze its fundraising activities, financial performance, beneficiary distributions, projects, and volunteer operations.

The goal is to transform raw data into meaningful insights that can support management decisions and improve operational efficiency.

**Note:** This project uses synthetic data generated for learning and demonstration purposes. It does not contain real charity records.

## Tools & Technologies
- Python – Data Generation using Faker
- SQL Server – Data Storage and Management
- Power BI – Data Modeling, Analysis, and Visualization
- CSV – Data Source Files

## Dataset Overview
The project contains 11 related datasets covering the main operations of a charitable organization:

| Dataset | Description |
|---|---|
| Governorates | Geographic information |
| Programs | Charity programs and categories |
| Donors | Donor information |
| Beneficiaries | Beneficiary information |
| Volunteers | Volunteer information |
| Donations | Donation transactions |
| Donation_Allocations | Allocation of donations to programs |
| Expenses | Financial expenses |
| Projects | Charity projects |
| Distributions | Aid distribution records |
| Volunteer_Activities | Volunteer activities |

**Geographical Coverage:** 20 Egyptian governorates.

**Data Period:** January 2024 – October 2025.

## Data Generation
Synthetic data was generated using Python and the Faker library.

The process included:
1. Defining the charity's main business operations.
2. Designing the database structure and identifying the required tables.
3. Establishing relationships between datasets using IDs.
4. Generating interconnected synthetic records.
5. Exporting the datasets into CSV files.
6. Importing the data into SQL Server and Power BI for analysis.

## Main Analytical Areas

### 1. Donations & Fundraising
- Total donations received.
- Donation trends over time.
- Donor analysis and top contributors.
- Donation status and payment channels.
- Donation allocation across programs.

### 2. Beneficiary Impact
- Beneficiary distribution by governorate.
- Beneficiary priorities and characteristics.
- Aid distribution analysis.
- Delivery performance and SLA monitoring.

### 3. Financial Performance
- Expense analysis by category and program.
- Approved expenses monitoring.
- Project budgets and spending.
- Project progress and status.

### 4. Volunteer Performance
- Volunteer distribution and roles.
- Volunteer activities and participation.
- Volunteer performance analysis.

## Dashboard Preview

### Dashboard Overview
![Dashboard Overview](Dashboard-Overview.png)

![Dashboard Overview 1](Dashboard-Overview%201.png)

![Dashboard Overview 2](Dashboard-Overview%202.png)

## Project Files
- `charity.pbix` – Power BI dashboard.
- `generate_charity.py` – Python data generation script.
- CSV files – Project datasets.
- Dashboard screenshots – Visual representation of the analysis.

## Business Value
This project demonstrates how data analytics can help charitable organizations:
- Improve fundraising strategies.
- Allocate donations more effectively.
- Monitor expenses and budgets.
- Improve aid distribution.
- Track project performance.
- Support data-driven decision-making.

## Author
**Data Analytics Portfolio Project**
