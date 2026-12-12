

|  Chesapeake Community Connection Website Software Test Plan Version 2.0 Dec 1, 2026  |
| ----- |

**Table of Contents**

[**1\.  Introduction**](#1-introduction)

* [1.1 Purpose](#11-purpose)

* [1.2 Scope](#12-scope)

* [1.3 Definitions, Acronyms, and Abbreviations](#13-definitions-acronyms-and-abbreviations)

* [1.4 Document References](#14-document-references)

* [1.5 System Overview](#15-system-overview)

[**2\. Requirements to be Tested**](#2-requirements-to-be-tested)

[**3\. Testing Approach**](#3-testing-approach)

[**4\. Test Process**](#4-test-process)

[**5\. Reporting and Corrective Actions**](#5-reporting-and-corrective-actions)

[**6\. Test Environment**](#6-test-environment)

[**7\. Test Procedures**](#7-test-procedures)

[**8\.  Miscellaneous**](#8-miscellaneous)

**Revision History**

| Date | Version | Description | Author(s) |
| :---: | :---: | :---: | :---: |
|  October 30th, 2023 | 1.0 | Initial version Of STP | Kylie Hall John Heinig Malik Hill Naheed John Yaro Kulchyckyj Isabella Stephens  Brittany Brenneman |
|  January 24th, 2024 |  1.0 | Start of revisions for 2024 | Daniel Reina Alex Ochman Gavin McDonald John Heinig Kendahl Michael Shively   |
| Dec 1  | 2.0  | Start of revisions for 2024  | Claudia Woodbury  |

# **1\. Introduction**

## **1.1 Purpose**

The purpose of this document is to formally state the procedures to be used for manually testing the software product and identify specific test cases. It will provide all testing processes, approaches, environments, and procedures that will be performed for each requirement to be tested.

## **1.2 Scope**

The Software Test Plan (STP) establishes a thoroughly detailed plan for the testing of all software requirements in the Chesapeake Community Connection website. First, in Section 2 (Requirements to Be Tested) the document will state all requirements that will be tested from the SRS document where none will be excluded for this project. Secondly, in Section 3 the approaches and techniques used for testing in this project will be stated. Thirdly, in Section 4 the use of test processes will be discussed including unit testing, integration testing, validation testing, and system testing. Fourthly, in Section 5 the process of reporting and correcting any errors, defects, or bugs found during testing will be stated. Fifthly, in Section 6 all test environments will be recorded including any resources necessary to do such testing including hardware, interfaces, and software. Lastly, in Section 7 all test cases will be documented including the test number, author(s), the date, revisions, test purpose, procedure, and the measure of success.

## **1.3 Definitions, Acronyms, and Abbreviations**

| Acronym | Meaning |
| :---: | :---: |
| SRS | Software Requirements Specification |
| STP | Software Test Plan |

## **1.4 Document References** 

| Document Title | Version | Date | Author(s) |
| :---: | :---: | :---: | :---: |
| Software Requirements Specification | 1.0 | January 24th, 2024 | Kylie Hall John Heinig Malik Hill Naheed John Yaro Kulchyckyj Isabella Stephens  Brittany Brenneman |
| STP Testing Tracking | 1.0 | 10/23/23 | Kylie Hall John Heinig Malik Hill Naheed John Yaro Kulchyckyj Isabella Stephens  Brittany Brenneman |

##  **1.5 System Overview**

The Chesapeake Community Connection website serves as a hub for improving connections and knowledge exchange within the Chesapeake Community. Its core function is to encourage users to share their environmental stories in audiovisual formats; specifically, the website shall focus on community solutions and the current innovation involved in finding solutions to environmental conflicts.The platform features an accessible user interface accompanied with a designated page explaining the user interface and its capabilities, content submission capabilities, admin oversight for safety, a filtering system for efficient content discovery, and an interactive map system highlighting community-related locations. It ensures seamless access on both mobile and desktop devices through the Google Chrome browser, facilitating widespread community engagement and knowledge sharing.

# **2\. Requirements to be Tested** 

The requirements tested in this document will include all requirements from the SRS document where none will be excluded from testing.  
                  

# **3\. Testing Approach** 

The requirements tested will be done using a combination of white box and black box testing. White box testing will test the internal workings and program logic of the software which is useful to verify input-output flow and the usability of the software. Black box testing will test for the validation of behavioral aspects of the software which is useful to validate the uncovered behavior or performance errors, interface errors, and errors in data structures. Both white box and black box testing approaches will be used complementary to each other in testing procedures.

# **4\. Test Process** 

Unit testing, integration testing, validation testing, and system testing will all be used within this STP. Unit testing will be written before the code is written to ensure the internal processing logic and data structures align with this predetermined test procedure. Unit testing will be performed on a personal laptop using Dell hardware with an 11th generation Intel i5 processor, 8.00 GB RAM, and using Windows 11 Pro software on the St. Mary’s College of Maryland Campus. Integration testing will be used to bring together many aspects of internal logic to overall test a specific function. Integration testing will be performed on a personal laptop using Dell hardware using Windows 11 Pro Software on the St. Mary’s College of Maryland Campus. System testing will be used to test software in the environment it will be incorporated into during deployment and is based on system engineering.

# **5\. Reporting and Corrective Actions** 

Within the STP Testing Tracking document, the process used to record errors (found during testing) is to mark the Pass/Fail column as FAIL. The tester can then create an error on the GitHub repo so that a R&D team member can  Additionally, there is a column designated for taking note of what happened instead of the expected result and a section for additional comments. As testing is being conducted, should issues arise they will be brought up during our team meetings by those that found the errors. After a test procedure passes the evaluation it will be marked as PASS under the Pass/Fail column changing the test row to green. 

# **6\. Test Environment** 

Tests are performed while running the site through a Python Virtual Environment using team members' personal computers.

# **7\. Test Procedures** 

In the [Test Log](FA26%20Test_%20_Log.md), procedures of all tests shall be detailed. The same procedures are included in the [Testing Tracking Document](26FA%20STP_Testing_Tracking.md) which compiles all test results and related remarks.

* Test \#: An ID number associated with the test. Composed of an abbreviation of the SRS heading test is associated with and a unique number to differentiate it from other tests.   
* SRS \#: The respective SRS requirement associated with the test.   
* Test Author: The name of the person who wrote the test.  
* Date: The date of when the test was written.   
* Test Evaluator: The name of the person conducting the test.  
* Evaluation Date: The date of when the test was evaluated.  
* Previous Evaluation Date: Should the test go through multiple versions, the date of when the test was previously evaluated.  
* Version Number: The version number of the test.  
* Test Purpose: A short description of the purpose of the test.  
* Test Procedures: A step by step process describing the steps needed to take place to properly evaluate the test.  
* Measure of Success: A short description of what a successful test should result in.  
* Pass/Fail: A section to denote is the test evaluation Passed or Failed  
* Failed Result: Short description of what happened instead of the expected result  
* Comment: Any additional comments/updates about the test.

All processes of automated smoke testing (developed SP26) are detailed in [the QA README](../../../../qa/README.md) and all tests are located in the [ui folder](../../../../qa/ui/). These tests check that the specific page loads properly so that more specific testing can occur.

# **8\. Miscellaneous** 

No miscellaneous information at this time.