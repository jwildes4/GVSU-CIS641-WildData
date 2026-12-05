# Overview

This Software Requirements Specification (SRS) defines the functional and non-functional requirements for the ExcelFlow system, which is a web-based application designed to streamline the process of importing Excel spreadsheet data into a PostgreSQL database. This document also describes the change management plan, establishes traceability between software requirements and system design artifacts, and shows references to other supporting project documentation.

# Software Requirements

The software requirements are divided into functional and non-functional requirements. Functional requirements describe the operations and capabilities that ExcelFlow must provide, while non-functional requirements describe the quality attributes, constraints, and operational characteristics of the system. Each requirement is assigned a unique identifier to support testing, verification, and traceability.

## Functional Requirements

### Spreadsheet Processing & Column Mapping

| ID | Requirement |
| :---: | --- |
| FR1 | The system shall allow users to upload Excel spreadsheets in .xlsx format through a web-based interface. |
| FR2 | The system shall reject spreadsheets that cannot be read or contain no data records. |
| FR3 | The system shall extract column headers from the first row of the first worksheet of an uploaded spreadsheet. |
| FR4 | The system shall display a preview of up to the first five data rows of an uploaded spreadsheet. |
| FR5 | The system shall allow users to map spreadsheet columns to the pre-determined PostgreSQL customer fields through selectable dropdown menus. |
| FR6 | The system shall automatically suggest column mappings when spreadsheet column names exactly match database field names. |
| FR7 | The system shall prevent users from saving a column mapping when any required database field is unmapped. |
| FR8 | The system shall prevent users from mapping the same spreadsheet column to more than one database field. |

### Data Validation & Database Import

| ID | Requirement |
| :---: | --- |
| FR9 | The system shall identify missing values in required customer fields, including customer ID, first name, last name, and email address. |
| FR10 | The system shall validate that customer IDs are integers within the PostgreSQL INTEGER data type range. |
| FR11 | The system shall identify customer IDs that duplicate an earlier customer ID in the uploaded spreadsheet. |
| FR12 | The system shall identify customer IDs that already exist in the destination database table. |
| FR13 | The system shall validate that customer first and last names contain text and are not larger than 100 characters each. |
| FR14 | The system shall validate that email addresses follow the expected email format and are not larger than 255 characters. |
| FR15 | The system shall validate that customer ages, when provided, are integers between 0 and 120 (inclusive). |
| FR16 | The system shall generate a validation report containing the total number of records, valid records, invalid records, and identified validation errors. |
| FR17 | The system shall prevent database imports when any spreadsheet record fails validation. |
| FR18 | The system shall re-validate spreadsheet data and column mappings before inserting validated customer records into PostgreSQL. |
| FR19 | The system shall automatically assign a creation timestamp to each customer record when inserted into PostgreSQL. |
| FR20 | The system shall display an import confirmation containing the number of successfully imported records after a successful database import. |

## Non-Functional Requirements

### Usability & User Interface

| ID | Requirement |
| :---: | --- |
| NFR1 | The system shall use a consistent header, footer, color scheme, text organization, and button styling across all application pages. |
| NFR2 | The system shall display a four-stage workflow indicator showing the upload, mapping, validation, and import stages. |
| NFR3 | The system shall differentiate required database fields from optional database fields using visible text labels during column mapping. |
| NFR4 | The system shall present validation errors with the corresponding spreadsheet row number, database field name, and descriptive error message. |
| NFR5 | The system shall visually differentiate successful operations from unsuccessful operations using descriptive messages and distinct colors. |
| NFR6 | The system shall support navigation back to the column mapping page while keeping previously saved column mappings for the current spreadsheet. |

### Security, Reliability, & Maintainability

| ID | Requirement |
| :---: | --- |
| NFR7 | The system shall store database connection credentials and the Flask secret key in environment variables instead of hardcoding them in the app source code. |
| NFR8 | The system shall enforce a maximum spreadsheet upload request size of 5 MB and display an error message when this limit is exceeded. |
| NFR9 | The system shall use parameterized SQL statements when inserting customer records into PostgreSQL. |
| NFR10 | The system shall perform database imports using a transaction so that no records from an unsuccessful insertion transaction are committed. |
| NFR11 | The system shall display a user-readable error message instead of raw database exception details when a database import fails. |
| NFR12 | The system shall separate spreadsheet processing, column mapping, data validation, database connectivity, and application routing into distinct Python modules. |
| NFR13 | The system shall provide an automated test suite with at least 15 tests covering spreadsheet processing, column mapping, and data validation. |

# Change Management Plan

The implementation of ExcelFlow in an organization requires a structured change management approach to ensure successful adoption, integration with existing business processes, and continued effective operations. The following plan describes how an organization can transition from its existing manual Excel-to-database workflow to the automated workflow provided by ExcelFlow.

## 1. Stakeholder Communication & Preparation

Before introducing ExcelFlow, project stakeholders should find the employees responsible for preparing spreadsheets, validating customer information, and importing data into the organization's database. These employees should be briefed on the application's purpose, expected benefits, and anticipated changes to their existing work responsibilities.

The organization should communicate that ExcelFlow is intended to reduce repetitive manual data entry and improve data quality instead of eliminate the need for employee oversight. Employees will remain responsible for reviewing spreadsheet contents, correcting validation errors, and confirming that imported records meet business requirements.

Feedback should be collected from users before implementation to identify concerns, existing workflow dependencies, and potential road blockers to adoption. This feedback can then help determine whether additional training, documentation, or system changes are needed.

## 2. User Training & Documentation

Employees should participate in an introductory training session demonstrating the complete ExcelFlow workflow. The session should explain how to prepare an Excel spreadsheet, upload the file, map spreadsheet columns to database fields, interpret validation results, and complete a database import.

Training should include example exercises using both valid and invalid sample spreadsheets. Employees should then practice identifying missing required values, correcting invalid email addresses, resolving duplicate customer IDs, and successfully importing corrected records. This practice will allow users to become familiar with the system without messing with production data.

The organization should provide accessible reference documentation that explains the application's supported spreadsheet format, required database fields, validation rules, and common error messages. Employees should be able to show their ability to complete a successful import and fix common validation errors before using the app on their own.

## 3. Integration with Existing Processes & Software

The organization's existing Excel-based data preparation process should be reviewed to ensure that spreadsheets are compatible with ExcelFlow's supported file format and database structure. Existing spreadsheets might require minor formatting changes, like putting column headers in the first row and ensuring that required customer information is available.

The organization's database administrators should review the PostgreSQL destination table, field definitions, data constraints, and database access requirements. ExcelFlow should initially be configured to connect to a development (non-production) PostgreSQL database so that testing can be done without affecting existing business records.

The application should be evaluated alongside the organization's existing reporting tools, database management processes, and downstream applications. Database admins should verify that imported records remain compatible with existing queries, reports, and business processes.

Because the current version of ExcelFlow is a local minimum viable product (MVP), additional deployment considerations need to be addressed before organization-wide production use. These considerations would be user authentication, authorization, secure communication, database access controls, and organizational data policies.

## 4. Pilot Implementation & Adoption

ExcelFlow should initially be introduced to a small group of employees that handle the importing of customer data. During the pilot phase, employees should use representative spreadsheets in a controlled testing environment and compare the results against the organization's existing manual import process.

The pilot should look at import accuracy, validation effectiveness, processing time, ease of use, and employee satisfaction. Any discrepancies found between expected and actual results should be documented and investigated further before expanding adoption.

After successful pilot testing and completion of the required production deployment controls, the organization can then gradually introduce ExcelFlow to more people. The existing manual import process should stay available during the transition as a temporary fall-back option in case significant issues come up.

## 5. Issue Discovery & Resolution

The organization should come up with a defined process for reporting application issues. Employees should submit identified problems through an existing help desk or issue-tracking system, including a description of the problem, relevant error messages, and the steps required to reproduce the issue.

Reported issues should be categorized according to their severity and business impact. Issues involving incorrect database records, failed transactions, or potential data loss should receive the highest priority. Minor usability concerns and enhancement requests can be addressed through planned maintenance activities. Developers or certain app support personnel should investigate reported issues, make corrections, and verify that the corrections do not negatively affect existing functionality. Automated unit tests and manual end-to-end testing should be done before releasing updated versions of the app.

Also, employees should be notified when reported issues have been resolved; they should be provided with updated documentation or training when changes affect their workflow.

## 6. Ongoing Evaluation & Continuous Improvement

After implementation, the organization should periodically evaluate ExcelFlow's usage and effectiveness. Relevant metrics to measure would be import processing time, validation error rates, successful import rates, and employee feedback.

These measurements should be compared against the organization's previous manual import process to see whether ExcelFlow provides measurable improvements in efficiency and data quality. The results should then be used to identify opportunities for improving the application and its supporting business processes.

Potential future enhancements for this would include support for additional destination tables, reusable column mappings, downloadable validation reports, and more spreadsheet formats. Overall enhancement requests should be considered and prioritized according to their business value, cost, and impact on existing functionality.

# Traceability Links

This section establishes traceability between the software requirements and the system analysis and design artifacts developed throughout the ExcelFlow project. Traceability ensures that each artifact supports one or more identified software requirements and provides a means of verifying that the system design addresses the specified requirements.

## Use Case Diagram Traceability

The following table shows traceability between the use cases from the final ExcelFlow use case diagrams and the functional and non-functional requirements that they support.

[Use Case Diagrams - Final](../artifacts/use_case_diagrams_final.png)

| Artifact ID | Artifact Name | Requirement ID |
| :---: | --- | --- |
| UseCase1 | Upload Excel Spreadsheet | FR1-2, NFR8 |
| UseCase2 | View Spreadsheet Columns & Data Preview | FR3-4 |
| UseCase3 | Map Columns to Database Fields | FR5-6, NFR3, NFR6 |
| UseCase4 | Save Column Mapping | FR7-8 |
| UseCase5 | Validate Spreadsheet Data | FR9-15 |
| UseCase6 | View Validation Results | FR16, NFR4-5 |
| UseCase7 | Import Validated Data | FR17-19, NFR9-11 |
| UseCase8 | View Import Confirmation | FR20, NFR5 |

## Class Diagram Traceability

The following table shows traceability between the classes from the final ExcelFlow class diagram and the functional and non-functional requirements that they support.

[Class Diagram - Final](../artifacts/class_diagram_final.png)

| Artifact Name | Requirement ID |
| --- | --- |
| ExcelFlowController | FR1-8, FR16-18, FR20, NFR6, NFR8, NFR11-12 |
| Spreadsheet | FR2-4, NFR12 |
| ColumnMapping | FR5-8, NFR3, NFR6, NFR12 |
| DataValidator | FR9-18, NFR4, NFR12 |
| Customer | FR9-15 |
| ExternalDataRepository | FR12, FR19-20, NFR7, NFR9-10, NFR12 |

- Note: the created_timestamp attribute is automatically generated by PostgreSQL during database insertion. It is not included in the Customer class because the class represents validated customer records prior to insertion. So then requirement FR19 is associated with the ExternalDataRepository class and its database import operation.

## Activity Diagram Traceability

The following table shows traceability between the activities from the final ExcelFlow activity diagrams (1 & 2) and the functional and non-functional requirements that they support.

| Artifact ID | Artifact Name | Requirement ID |
| :-------------: | :----------: | :----------: |
| [ActivityDiagram1](../artifacts/activity_diagram1_final.png) | Map Columns to Database Fields | FR1-5, FR7-8, NFR5, NFR8 |
| [ActivityDiagram2](../artifacts/activity_diagram2_final.png) | Validate Data and Import | FR9-20, NFR4-5, NFR10-11 |

## Requirements Not Linked to an Artifact

The following requirements are implemented in ExcelFlow but are not actually represented in the use case, class, or activity diagrams. These requirements mainly deal with UI consistency, app presentation, and automated testing.

| Requirement ID | Requirement Summary | Artifact |
| :---: | --- | :---: |
| NFR1 | Consistent user interface styling across application pages | TBD |
| NFR2 | Four-stage workflow indicator | TBD |
| NFR13 | Automated test suite with at least 15 tests | TBD |

# Software Artifacts

This software artifacts section provides links to the various software artifacts and project documentation developed throughout the analysis, design, and implementation of the ExcelFlow project.

## System Analysis & Design Artifacts

- [Activity Diagram 1 - Final](../artifacts/activity_diagram1_final.png)
- [Activity Diagram 1 - Week 4](../artifacts/activity_diagram1_week4.png)
- [Activity Diagram 2 - Final](../artifacts/activity_diagram2_final.png)
- [Activity Diagram 2 - Week 4](../artifacts/activity_diagram2_week4.png)
- [All Class Details - Final](../artifacts/all_class_details_hw5.pdf)
- [Class Diagram - Final](../artifacts/class_diagram_final.png)
- [Class Diagram - Week 5](../artifacts/class_diagram_week5.png)
- [CRC Card - Week 5](../artifacts/crc_card_week5.png)
- [Object Diagram - Final](../artifacts/object_diagram_final.png)
- [One Class Details - Week 10](../artifacts/one_class_details_week10.pdf)
- [Sample System Request - Week 3](../artifacts/sample_system_request_week3.pdf)
- [Sequence Diagram - Week 6](../artifacts/sequence_diagram_week6.png)
- [State Machine Diagram - Week 6](../artifacts/state_machine_diagram_week6.png)
- [Use Case Diagrams - Final](../artifacts/use_case_diagrams_final.png)
- [Use Case Diagrams - Week 4](../artifacts/use_case_diagrams_week4.png)

## Project Documentation

- [Project Proposal](proposal.md)
- [Software Requirements Specification - Original](software_requirements_specification.md)

## Implementation Resources

- [Project README](../README.md)
- [Application Source Code](../src/)
- [Automated Tests](../tests/)
- [Database Setup Script](../sql/setup.sql)
- [Valid Customers Spreadsheet](../sample_data/customers.xlsx)
- [Invalid Customers Spreadsheet](../sample_data/invalid_customers.xlsx)
