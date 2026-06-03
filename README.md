# Automated ETL Pipeline with Logging + MySQL

## Project Overview

This project is a professional automated ETL (Extract, Transform, Load) pipeline built using Python, Pandas, and MySQL.

The pipeline automatically detects CSV files, validates and transforms data, loads processed datasets into MySQL tables, archives successful files, isolates failed files, and generates detailed execution logs.

The project simulates a real-world batch ETL workflow used in data engineering and analytics systems.

## Features

- Dynamic CSV file detection
- Multi-file batch processing
- Automated MySQL table creation
- Data transformation and cleaning
- Schema validation
- Fault-tolerant processing
- Archive management for successful files
- Failed file isolation
- Detailed logging system
- Execution time tracking
- Modular ETL architecture

## Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Core ETL pipeline |
| Pandas | Data processing |
| MySQL | Database storage |
| SQLAlchemy | Database connection |
| PyMySQL | MySQL driver |
| Logging Module | Execution monitoring |
| Dotenv | Secure environment variables |

## ETL Workflow Architecture

```text
CSV Files
    ↓
Extract Layer
    ↓
Transformation Layer
    ↓
Validation Layer
    ↓
MySQL Loading
    ↓
Archive / Failed File Handling
    ↓
Execution Logging


---


## Project Structure

```text
etl_project/
│
├── archive/
├── data/
├── failed/
├── logs/
├── screenshots/
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   ├── logger.py
│   └── main.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md


## Project Screenshots

### Folder Structure

![Folder Structure](screenshots/folder_structure.png)

### Pipeline Logs

![Pipeline Logs](screenshots/pipeline_logs.png)

### MySQL Tables

![MySQL Tables](screenshots/mysql_tables.png)

### Loaded MySQL Data

![MySQL Data](screenshots/mysql_data.png)

### Failed File Handling

![Failed File Handling](screenshots/failed_file_handling.png)

### Archive Management

![Archive Management](screenshots/archive_management.png)


## How to Run the Project
### Prerequisites

- Python 3.x
- MySQL Server
- MySQL Workbench
- Required Python libraries

### Install Required Libraries

pip install -r requirements.txt

###ADD MYSQL DATABASE SETUP
Create MySQL Database

```sql
CREATE DATABASE superstore_etl;
```
### ADD .env CONFIGURATION

### Configure Environment Variables

Create a `.env` file in the project root and add:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=superstore_etl
```


---



### Run the ETL Pipeline

```bash
python src/main.py
```

### Pipeline Workflow

1. Place CSV files into the `data/` folder
2. Run the ETL pipeline
3. Processed files move to `archive/`
4. Failed files move to `failed/`
5. Logs are generated inside `logs/`

## Future Improvements
- Implement Apache Airflow for workflow orchestration
- Add email alerts for ETL failures
- Integrate cloud storage (AWS S3 / Azure Blob)
- Add incremental loading support
- Dockerize the ETL pipeline
- Deploy pipeline on cloud platforms
- Add unit testing and CI/CD integration
- Create scheduling automation using cron jobs or Task Scheduler


## Author

Developed by Krishan as part of a Data Engineering & Analytics portfolio project.


