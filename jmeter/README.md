1. Introduction

As part of my Salesforce QA assessment, I used Apache JMeter to perform performance testing on the Salesforce REST API.

The main objective of this task was to check how the Salesforce API handles multiple users sending requests at the same time and to understand its response time, performance and reliability under load.

I used JMeter to send SOQL queries to Salesforce and verify that the API was returning the expected response.

2. API Details

I used the Salesforce REST API Query endpoint to retrieve Lead records.

HTTP Method: GET

Endpoint: /services/data/v66.0/query/

SOQL Query: SELECT Id, Name FROM Lead LIMIT 10

The query retrieves up to 10 Lead records along with their IDs and names.

3. Load Test Configuration

I configured the Thread Group to simulate multiple users accessing the Salesforce API.

Number of Threads (Users) = 10

Ramp-up Period = 60 seconds

Test Duration = 300 seconds (5 minutes)

Loop Count = 100

The purpose of this configuration was to gradually introduce 10 virtual users over 60 seconds and observe API performance during the test.

4. Authentication and Headers

I used the Salesforce OAuth access token to authenticate API requests.

The following headers were configured in HTTP Header Manager:

Authorization : Bearer Access Token

Accept : application/json

5. Response Assertions

I added Response Assertions to make sure that the API was not just responding, but also returning the expected response structure.

Assertion 1: HTTP Status Code Validation

Field to Test: Response Code

Matching Rule: Equals

Expected Value: 200

Assertion 2: JSON Response Validation

Field to Test: Response Data

Matching Rule: Contains

Patterns:

"records"

"totalSize"

6 . Performance Metrics

I used the JMeter Aggregate Report to analyse the test results.

The following metrics are important:

Average : Average response time of all requests

90% Line (p90) : 90% of requests completed within this response time

95% Line (p95) : 95% of requests completed within this response time

Error % : Percentage of failed requests

Throughput : Number of requests processed per unit of time

