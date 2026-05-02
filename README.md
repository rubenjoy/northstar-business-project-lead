# Northstar Business Project Lead

Northstar Business Project Lead is a full-stack construction intelligence platform designed to streamline project discovery and regional reporting. Built to handle the complexity of "brownfield" data environments, it provides stakeholders with sub-second filtering capabilities and robust data integrity for critical construction metrics

## AI Usage

AI tools used here and I stand behind my code.

## Assumptions

 - when pagination parameters missing, per_page and page not provided, the result will be limited to 10000. If a downstream requires all data such as: exporting as excel, I would like to suggest a clean separated endpoint.
 - the area parameter is optional.
 - project and companies relationship is 1-1. Furthermore project and project_are has identical relationship 1-1.

## System Compnents & Architecture

 1. The Edge Layer (Frontend Delivery)
    - **Static CDN** (NOT implemented right now): regionally static content hosting that optimize based on user location
    - **API Gateway** (NOT implemented right now): rate-limiting, authentication, and request routing
	- Frontend **AngularJS 1.8**: a business project catalog that searchable and exportable to a spreadsheet.
 2. The Logic Layer (Backend Service)
    - **ALB** (NOT implemented right now): distributes requests across all REST API instances to ensure high availability.
	- **Python Flask API** Cluster: containerized app image that deployable to a cloud platform and allow horizontal scalability to accomodate user peak traffic.
 3. The Persistence Layer (Data Storage)
    - **Relational Database**; provide multi-user concurrency and ACID compliance. A data repository approach that make SQLite swappable to another relational DB or even non relational DB such as: MongoDB
	- **Read Replicas**: multiple reading channel that serve heavy data delivery, such as: XLSX reporting.
 4. The Cache & Search Layer
    - **Distributed Cache** (.e.g: Redis/ ElasticCache) caching all "hot" / frequent requested area to reduce the costly persistence layer call.
	- **Search Engine** (.e.g: ElasticSearch) full-text search engine indexing all projects by keyword
 5. The Observability & Automation Layer:
    - **CI/CD Pipeline**
	- **Monitoring**: Cloudwatch or Grafana

## Tradeoffs

 - All column's data type is `TEXT`
   Searching on a text data type may cause the full-table text searching which has high latency. A production ready should have the correct data type and indexing to aid the search. 
   
   If text searching not avoidable, then ElasticSearch able to index the JSON document to make the search faster.
   
 - Lack of Security: Authentication and parameter cleansing/ sanitizing
   
   This aspect should be addressed before we promote the app to prod env.
 
 - Project table join  to project_area and Companies
 
   At the current implementation, only `project` resource available, which embed the company and project area. In the provided SQLite, there is no occurrence of duplication here.
   
 - Area not found
 
   when list projects is empty, the JSON response is an empty array. Aree not found error is more appropriate for `api/areas/{id}` endpoint.
   
 - Python Code is a single 'god' file
 
   `routes.py`, `repository.py`, `models.py` all these code are related to `project` resource so it is easier to write them into a single file at this stage. When the project going complex e.g.: adding more resources `area`, `company`, we should start separating the file for cohesion. Please look at the tree structure below.
   
```
  backend/
    app/
	  models/
	    project.py
		area.py
		company.py
  	  repository/
	    ...
	  routes/
	    ...
``` 
  
## How to Run / Test Locally

### Backend Python (Flask) REST API

 1. ensure Python version 3.13 installed and `glenigen.db` provided
 2. activate the virtual environment
    ```
	python -m venv venv
	source venv/bin/activate
	```
	if you are working on containerized environment such as: docker, your may skip this step
 3. `pip install -r requirements.txt`
 4. set the environment variable `NORTHSTAR_DB_PATH=path/to/your/glenigan.db`
 5. do database migration `alembic upgrade head`. NOTE: NOT implemented yet
 6. execute `python run.py`
 7. `curl localhost:5000/api/projects`: to test the running REST API

Troubleshooting backend problem

 - Database Locked
   ensure the `glenigan.db` is not write-locked by any processes
 - Module Not Found
   ensure the python dependencies installed
   
#### Development Guide

 - `pip install -r requirements-dev.txt`: to install development dependencies
 - `python -m pytest -v`: to test 
 - `ruff check backend/. --fix`: lint all codes before making any commit

### Frontend AngularJS 1.8 

 - `npm install`: to install all dependencies
 - `npm run dev`: to run development mode
