# Northstar Business Project Lead

Northstar Business Project Lead is a full-stack construction intelligence platform designed to streamline project discovery and regional reporting. Built to handle the complexity of "brownfield" data environments, it provides stakeholders with sub-second filtering capabilities and robust data integrity for critical construction metrics

## Assumptions

 - pagination default: page=1, per_page=20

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

 - all columns data type TEXT => full-text indexing
 - parameter sanitazion
 - project area and companies using JOIN
 - user tier: free, paid, gold-tier

## How to Run / Test Locally
