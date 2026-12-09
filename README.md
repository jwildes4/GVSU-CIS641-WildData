# Team WildData - ExcelFlow Project

My **ExcelFlow** project is a web-based application that streamlines the process of importing Excel spreadsheet data into a PostgreSQL database. The application allows users to upload spreadsheets, map Excel columns to database fields, validate data, identify invalid records, and finally import validated data into PostgreSQL.

This system helps to reduce the manual data entry, improve data quality, and simplify the overall Excel-to-database import process. The purpose of the project is to provide a practical, user-friendly web solution for people and organizations that regularly need to transfer spreadsheet data into structured databases.

## Team Members and Roles

* [Jack Wildes](https://github.com/jwildes4/CIS641-HW2-Wildes.git) (working individually)

## Features

- Excel spreadsheet upload (.xlsx)
- Automatic spreadsheet column detection
- Spreadsheet data preview
- Interactive column mapping
- Required field and data type validation
- Customer email format and age range validation
- Duplicate customer ID detection within spreadsheets and the database
- Detailed validation error reporting
- Transaction-based PostgreSQL data import
- Automatic record creation timestamps
- Import confirmation and record counts
- Automated unit testing

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application-specific logic |
| Flask | Web application framework |
| HTML | User interface structure for pages |
| CSS | User interface styling |
| PostgreSQL | Relational database management |
| Pandas | Spreadsheet processing |
| OpenPyXL | Excel file support |
| Psycopg | PostgreSQL connectivity |
| Python-dotenv | Environment configuration |
| Pytest | Automated testing |
| Git and GitHub | Version control and project management |

## Prerequisites

The following software tools are required in order to install and run ExcelFlow:

- Python 3.10 or later
- PostgreSQL
- Git
- pip
- A web browser

The following are optional dev tools:

- Visual Studio Code (VS Code)
- Windows Subsystem for Linux (WSL)
- pgAdmin 4

## Installation Instructions

### 1. Clone the Repository

Clone this GitHub repository and go to the root directory:

```bash
git clone https://github.com/jwildes4/GVSU-CIS641-WildData.git
cd GVSU-CIS641-WildData
```

### 2. Create a Python Virtual Environment

For Linux, macOS, or WSL:

```bash
python3 -m venv venv
source venv/bin/activate
```

For Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

With the virtual environment activated, install the required Python packages:

```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Ensure that PostgreSQL is installed and running on your local machine.

If PostgreSQL is not already installed, refer to the following resources for installation and initial configuration:

- [PostgreSQL Downloads & Installation](https://www.postgresql.org/download/)
- [PostgreSQL Getting Started Guide](https://www.postgresql.org/docs/current/tutorial-start.html)
- [pgAdmin Documentation](https://www.pgadmin.org/docs/pgadmin4/latest/) (optional graphical database management tool)

Once PostgreSQL is installed and running, connect to the PostgreSQL server using an administrative account (typically `postgres`). This can be done using pgAdmin's Query Tool or the PostgreSQL command-line interface (`psql`).

For example, using the command-line interface:

**Linux or WSL:**

```bash
sudo -u postgres psql
```

**Windows (with psql available in PATH):**

```powershell
psql -h localhost -U postgres
```

These commands assume a standard local PostgreSQL installation. Adjust the connection settings if your installation uses a different configuration.

Once connected, execute the following SQL statements separately to create the database user and database required by ExcelFlow:

```sql
CREATE USER excelflow_user WITH PASSWORD '<password>';
```

```sql
CREATE DATABASE excelflow OWNER excelflow_user;
```

Replace `<password>` with a password of your choice

Connect to the newly created `excelflow` database as `excelflow_user` and execute the SQL statement shown in [sql/setup.sql](sql/setup.sql)

Also as an alternate way, the setup script can be executed from the repository root using the PostgreSQL command-line interface (CLI):

```bash
psql -h localhost -p 5432 -U excelflow_user -d excelflow -f sql/setup.sql
```

Adjust the port number if your PostgreSQL installation uses a different port (e.g., I had to use port 5433)

The setup script creates the `customers` table with the following structure:

| Column | Data Type | Description |
|---|---|---|
| customer_id | INTEGER | Primary key |
| first_name | VARCHAR(100) | Required customer first name |
| last_name | VARCHAR(100) | Required customer last name |
| email | VARCHAR(255) | Required customer email address |
| age | INTEGER | Optional customer age between 0 and 120 |
| created_timestamp | TIMESTAMPTZ | Automatically generated record creation timestamp |

### 5. Configure Environment Variables

Create a copy of `.env.example` named `.env`.

For Linux, macOS, or WSL:

```bash
cp .env.example .env
```

For Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Update the `.env` file with the correct PostgreSQL connection information:

```dotenv
DB_HOST=localhost
DB_PORT=5432
DB_NAME=excelflow
DB_USER=excelflow_user
DB_PASSWORD=your_password
FLASK_SECRET_KEY=<your_secret_key>
```

The PostgreSQL port can differ depending on the installation. The default PostgreSQL port is 5432, but I had to use port 5433 for my ExcelFlow development environment.

To generate the secure Flask secret key, use the following command:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Copy the generated value into the `FLASK_SECRET_KEY` environment variable

The `.env` file contains sensitive configuration information and is excluded from the Git version control using `.gitignore`

## Run Instructions

First, make sure that PostgreSQL is running and that the Python virtual environment is activated.

Then, from the root directory of the repository, execute:

```bash
python src/main.py
```

Then, open the following address in a web browser (e.g., Chrome):

[http://127.0.0.1:5000](http://127.0.0.1:5000)

The ExcelFlow application should now be running locally

To stop the application, press `Ctrl+C` in the terminal

## Application Usage

### Step 1: Upload Spreadsheet

- Select an Excel spreadsheet in `.xlsx` format
- Click **Upload Spreadsheet**
- ExcelFlow detects the spreadsheet columns and displays a preview of the first five data rows
- Click **Continue to Column Mapping**

### Step 2: Map Columns

- Map the spreadsheet columns to their corresponding PostgreSQL database fields
- Ensure that all required database fields are mapped
- Click **Save Column Mapping**
- Click **Validate Data** to proceed

### Step 3: Validate Data

ExcelFlow validates the spreadsheet data according to the following rules:

- Required fields must contain values
- Customer IDs must be valid integers
- Customer IDs must be unique within the spreadsheet
- Customer IDs must not already exist in the database
- First and last names must contain valid text
- Email addresses must follow the expected email format
- Field values must comply with database length constraints
- Customer ages, when provided, must be integers between 0 and 120

The system displays the total number of records, valid records, and invalid records.

If validation errors are identified, the system displays the affected spreadsheet rows, database fields, and error descriptions. All validation errors must be resolved before the import can proceed.

### Step 4: Import Data

- Once all records pass validation, click **Import into PostgreSQL**
- ExcelFlow revalidates the data before performing the import
- Validated records are inserted into the PostgreSQL database within a transaction
- PostgreSQL automatically assigns a `created_timestamp` value to each inserted record
- ExcelFlow displays an import confirmation and the number of successfully imported records

Users can then upload another spreadsheet to begin a new import.

## Application Screenshots

The following screenshots demonstrate the functionality of the ExcelFlow application throughout the spreadsheet upload, column mapping, data validation, and database import workflow.

### Spreadsheet Upload

The initial ExcelFlow interface allows users to select and upload an Excel spreadsheet.

![Spreadsheet Upload](assets/screenshots/spreadsheet_upload.png)

### Spreadsheet Data Preview

ExcelFlow detects the spreadsheet column headers and displays a preview of the uploaded data.

![Spreadsheet Data Preview](assets/screenshots/data_preview.png)

### Column Mapping

Users map spreadsheet columns to the corresponding PostgreSQL database fields before going to data validation.

![Column Mapping](assets/screenshots/column_mapping.png)

### Successful Data Validation

ExcelFlow displays validation results and record counts, allowing the import to proceed when all records are valid.

![Successful Validation](assets/screenshots/validation_success.png)

### Data Validation Errors

ExcelFlow identifies invalid records and provides detailed error messages while preventing invalid database imports.

![Validation Errors](assets/screenshots/validation_errors.png)

### Successful Database Import

ExcelFlow confirms a successful database import and displays the number of imported customer records.

![Successful Import](assets/screenshots/import_success.png)

### PostgreSQL Database Records

The imported customer records are stored in PostgreSQL with automatically generated creation timestamps.

![PostgreSQL Database Records](assets/screenshots/database_records.png)

## Testing

### Automated Testing

ExcelFlow includes automated unit tests for spreadsheet processing, column mapping, and data validation.

To execute the automated test suite, run the following command from the root of the repository:

```bash
python -m pytest -v
```

This specific automated test suite has 15 tests that cover the following components:

| Component | Number of Tests |
|---|---:|
| Spreadsheet Processing | 2 |
| Column Mapping | 5 |
| Data Validation | 8 |
| **Total** | **15** |

Note: the automated tests do not require the Flask application to be running or an active PostgreSQL database connection.

### Manual Testing

Two sample spreadsheets are provided for manual testing:

- [Valid Customers Spreadsheet](sample_data/customers.xlsx)
- [Invalid Customers Spreadsheet](sample_data/invalid_customers.xlsx)

The valid spreadsheet process shows a successful upload, column mapping, validation, and database import process when its customer IDs do not already exist in the database.

The invalid spreadsheet process demonstrates validation error detection, error reporting, and prevention of invalid database imports.

Additional manual testing includes:

- Database connectivity
- Spreadsheet data previews
- Column mapping persistence
- User interface navigation
- Successful database transactions
- Duplicate database record prevention
- Import confirmation and record counts
- Automatic record creation timestamps

Imported records can be verified in PostgreSQL using the following SQL query:

```sql
SELECT *
FROM customers
ORDER BY created_timestamp DESC, customer_id ASC;
```

## Project Structure

```text
GVSU-CIS641-WildData/
├── artifacts/
├── assets/
├── docs/
├── sample_data/
│   ├── customers.xlsx
│   └── invalid_customers.xlsx
├── sql/
│   └── setup.sql
├── src/
│   ├── database.py
│   ├── main.py
│   ├── mapping.py
│   ├── spreadsheet.py
│   ├── validation.py
│   ├── templates/
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── mapping.html
│   │   └── results.html
│   └── static/
│       └── style.css
├── tests/
│   ├── conftest.py
│   ├── test_mapping.py
│   ├── test_spreadsheet.py
│   └── test_validation.py
├── .env.example
├── .gitignore
├── README.md
├── _config.yml
└── requirements.txt
```

### Directory Descriptions

| Directory | Description |
|---|---|
| artifacts/ | System analysis and design artifacts |
| assets/ | GitHub page SCSS and application screenshots |
| docs/ | Project documentation and software requirements |
| sample_data/ | Sample spreadsheets for application testing |
| sql/ | PostgreSQL database setup script |
| src/ | Application source code |
| src/templates/ | HTML user interface templates |
| src/static/ | CSS stylesheets and static resources |
| tests/ | Automated Python unit tests |

## System Scope and Limitations

The current version of ExcelFlow is a minimum viable product (MVP) with the following scope and limitations:

- Supports Excel spreadsheets in `.xlsx` format
- Processes the first worksheet of each spreadsheet
- Requires spreadsheet column headers in the first row
- Enforces a 5 MB upload request limit
- Supports a predefined PostgreSQL `customers` table
- Supports insertion of new records rather than updating existing records
- Requires all records to pass validation before import
- Operates as a local, single-user application without user authentication
- Temporary uploaded files can remain if a user abandons the import process
- Is intended for development and demonstration purposes (not full production deployment)

Future versions could expand the functionality to support multiple destination tables, additional spreadsheet formats, user authentication, reusable column mappings, downloadable validation reports, etc.

## Artifacts & Documents

### System Analysis & Design Artifacts

- [Activity Diagram 1 - Final](artifacts/activity_diagram1_final.png)
- [Activity Diagram 1 - Week 4](artifacts/activity_diagram1_week4.png)
- [Activity Diagram 2 - Final](artifacts/activity_diagram2_final.png)
- [Activity Diagram 2 - Week 4](artifacts/activity_diagram2_week4.png)
- [All Class Details - Final](artifacts/all_class_details_hw5.pdf)
- [Class Diagram - Final](artifacts/class_diagram_final.png)
- [Class Diagram - Week 5](artifacts/class_diagram_week5.png)
- [CRC Card - Week 5](artifacts/crc_card_week5.png)
- [Object Diagram - Final](artifacts/object_diagram_final.png)
- [One Class Details - Week 10](artifacts/one_class_details_week10.pdf)
- [Sample System Request - Week 3](artifacts/sample_system_request_week3.pdf)
- [Sequence Diagram - Week 6](artifacts/sequence_diagram_week6.png)
- [State Machine Diagram - Week 6](artifacts/state_machine_diagram_week6.png)
- [Use Case Diagrams - Final](artifacts/use_case_diagrams_final.png)
- [Use Case Diagrams - Week 4](artifacts/use_case_diagrams_week4.png)

### Project Documentation

- [Project Proposal](docs/proposal.md)
- [Software Requirements Specification - Final](docs/software_requirements_specification_final.md)
- [Software Requirements Specification - Original](docs/software_requirements_specification.md)
