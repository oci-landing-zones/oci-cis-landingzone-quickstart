# December 8, 2026 Release Notes - 3.5.1
1. [Fixes and Updates](#3-5-1-fixes)

## <a name="#3-5-1-fixes">Fixes and Updates</a>
Fixes:
- Fixed cross-tenancy resource discovery to search the destination tenancy for VCNs, volumes, buckets, and other resources, and resolved the destination Object Storage namespace only when writing reports to a bucket.

# November 13, 2026 Release Notes - 3.5.0
1. [SQLite Output](#3-5-0-sqlite-output)
1. [Network Visibility](#3-5-0-network-visibility)
1. [Dynamic Compliance Mappings](#3-5-0-compliance-mappings)
1. [Fixes and Updates](#3-5-0-fixes)

## <a name="#3-5-0-sqlite-output">SQLite Output</a>
- Added SQLite database output with `--output-to-sqlite` and `--raw`, storing data from generated CSV reports in a database alongside the report files. This provides a way for customers to write their own checks against the collected data using SQL queries.

## <a name="#3-5-0-network-visibility">Network Visibility</a>
- Added DRG route table collection for each Dynamic Routing Gateway.
- Added details to the network map and network reachability output.

## <a name="#3-5-0-compliance-mappings">Dynamic Compliance Mappings</a>
- Improved `ComplianceMappings` validation and HTML reporting to use configured framework names dynamically and make framework mappings more prominent. Related external issue: [212](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/212).

## <a name="#3-5-0-fixes">Fixes and Updates</a>
Updates:
- Added debug information for event rule checks to help identify failures involving rule placement, notification topics, and active subscriptions. Related external issue: [205](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/205).

Fixes:
- Fixed CIS recommendation 4.14 to check Cloud Guard coverage of the root compartment in addition to its enabled status.
- Fixed CIS recommendation 4.18 reporting a compliant status when there were zero compliant resources and one finding.
- Fixed missing report file generation for CIS recommendation 4.6.
- Fixed CIS recommendation 4.17 to evaluate whether Object Storage buckets exist before checking write-log availability, ensuring consistent results for an empty bucket inventory.

# September 23, 2026 Release Notes - 3.4.2
1. [IAM Group Requestability Check](#3-4-2-iam-group-requestability)
1. [Fixes and Updates](#3-4-2-fixes)

## <a name="#3-4-2-iam-group-requestability">IAM Group Requestability Check</a>
- Added a chec[k that verifies OCI IAM Identity Domain groups are not requestable.  This attribute allows users to request access to this group. For more information: [https://docs.oracle.com/en-us/iaas/Content/Identity/groups/create-groups.htm](https://docs.oracle.com/en-us/iaas/Content/Identity/groups/managinggroups.htm)

## <a name="#3-4-2-fixes">Fixes and Updates</a>
Updates:
- Corrected the Cloud Guard output field name to `cloud_guard_enabled`.
- Corrected the Autonomous Database customer-managed key check so databases using Oracle-managed keys are reported as findings and databases using customer-managed keys are reported as compliant. Related external issue: [214](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/214).
- Improved OBP documentation and output by documenting OCI Search limitations, including password-policy names in account-lockout results, correcting dynamic-group deep links and the IAM-8 description, and updating Autonomous Database documentation links. Related external issue: [210](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/210).

# August 14, 2026 Release Notes - 3.4.1
1. [Fixes and Updates](#3-4-1-fixes)

## <a name="#3-4-1-fixes">Fixes and Updates</a>
Updates:
- Updated the README with repository cloning and platform-specific script download instructions.

Fixes:
- Fixed `standard.sh` to create output in the current script directory when run from that directory instead of using its parent directory.

# August 7, 2026 Release Notes - 3.4.0
1. [Shell Script Migration](#3-4-0-shell-script)
1. [OCI Functions Deployment](#3-4-0-functions)
1. [Oracle SaaS Compliance Mappings](#3-4-0-saas-mappings)
1. [HTML Report Interface](#3-4-0-html-interface)
1. [Service Limits Flag](#3-4-0-service-limits)
1. [Fixes and Updates](#3-4-0-fixes)

## <a name="#3-4-0-shell-script">Shell Script Migration</a>
- Migrated the shell script into this repository so it can be maintained and released with the compliance checker.
- Added hash validation when report files are written to help detect subsequent file changes.
- Added output that records the script version, command-line parameters, and file hashes used for each run to improve troubleshooting and report traceability.

## <a name="#3-4-0-functions">OCI Functions Deployment</a>
- Added Terraform support for deploying the CIS Compliance Checker as an OCI Function. This includes the ability to run on a schedule and generate an email notification to Pre Authenticated Request (PAR) of the HTML report.

## <a name="#3-4-0-saas-mappings">Oracle SaaS Compliance Mappings</a>
- Extended **Compliance Mappings** with an **Oracle SaaS Benchmark** mapping category with some mapping added and more to come.

## <a name="#3-4-0-html-interface">HTML Report Interface</a>
- Enhanced the HTML report interface to provide a more user-friendly experience and Oracle Best Practice (OBP) check data in additon to the CIS OCI Benchmark checks.

## <a name="#3-4-0-service-limits">Service Limits Flag</a>
- Added a dedicated service-limits flag and removed service-limit checks from `--all-resources` execution.

## <a name="#3-4-0-fixes">Fixes and Updates</a>
Updates:
- Sorted XLSX report worksheets by CIS recommendation number.

# July 13, 2026 Release Notes - 3.3.0
1. [CIS Controls v8.1 Mapping](#3-3-0-cis-v8-mapping)
1. [OBP Reporting Improvements](#3-3-0-obp-reporting)
1. [Fixes and Updates](#3-3-0-fixes)

## <a name="#3-3-0-cis-v8-mapping">CIS Controls v8.1 Mapping</a>
- Added the `compliance-mapping.md` documentation to map the OCI Compliance Checker to CIS Controls v8.1 and expanded the mappings to include the Oracle Best Practice (OBP) checks.

## <a name="#3-3-0-obp-reporting">OBP Reporting Improvements</a>
- Added framework mapping columns to the OBP summary output.
- Added JSON output generation for the OBP summary report.

## <a name="#3-3-0-fixes">Fixes and Updates</a>
Updates:
- Added the list of regions the tool ran against to summary reports.
- Updated identity user record handling so that defined tags are serialized cleanly and freeform tags are included without breaking output rows. Related external issue: [207](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/207).
- Updated the copyright year in the compliance checker script to 2026.

Fixes:
- Fixed an OBP networking failure for multicloud tenancies where the script attempted to fetch backend-managed DRG details and exited instead of continuing collection.
- Fixed typos in OBP Cloud Guard output fields for target configuration detector values. Related external issue: [206](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/206).
- Fixed `OverflowError: Python int too large to convert to C long` on some Windows environments by lowering the CSV field size limit to a supported value. Related external issue: [208](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/208).

# May 1, 2026 Release Notes - 3.2.1
1. [Fixes and Updates](#3-2-1-fixes)

## <a name="#3-2-1-fixes">Fixes and Updates</a>
Updates:
- Updated CIS event rule checks to validate that referenced Oracle Notifications topics have an active subscription before reporting compliance and documented the behavior in the FAQ. Closes issue [186](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/186).
- Added FAQ guidance to clarify the success criteria for CIS recommendation 1.14 dynamic group evaluation. Closes issue [195](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/195).

Fixes:
- Fixed XLSX report generation for long worksheet names and larger CSV field sizes so reports created with `--raw`, `--obp`, and `--all-resources` generate successfully. Closes issue [202](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/202).
- Fixed `UnboundLocalError` in `generate_reports` when a scan completes without collecting errors before writing reports to Object Storage. Closes issue [203](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/203).

# March 19, 2026 Release Notes - 3.2.0
1. [New Features](#3-2-0-features)
1. [OBP Features](#3-2-0-obp-features)
1. [Fixes and Updates](#3-2-0-fixes)

## <a name="#3-2-0-features">New Features</a>
- Optimized Cloud Guard target fetching to reduce per-compartment iteration and improve runtime efficiency.
- Added output cleanup for compute instance files by removing metadata and extended metadata fields.
- Added output cleanup for user-related files by reducing persisted credential fields to required attributes only.
- Updated README guidance for memory usage considerations when running at scale.

## <a name="#3-2-0-obp-features">OBP Features</a>
- Seperated Networking OBP checks to be easier to use.
- Added OBP check for IPSec connection tunnel routing status to validate `BGP` routing (not `STATIC` or `POLICY`).
- Added OBP policy evaluation across compartment hierarchy.
- Added OBP check to identify critical Cloud Guard problems for operational follow-up.
- Added OBP check to validate Logging retention is at least 90 days.
- Added OBP check to validate account lockout threshold is greater than or equal to 5.

## <a name="#3-2-0-fixes">Fixes and Updates</a>
Fixes:
- Fixed CIS check 1.15 summary calculations to prevent negative compliance values caused by duplicate failing policy statement records. Related external issue: [178](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/178).
- Fixed `local variable 'user' referenced before assignment` error in identity domain user processing exception handling.
- Fixed tenancy password policy collection logic to run only when Identity Domains are not enabled.
- Fixed OBP title rendering in the summary report.
- Fixed Identity Domain dynamic group retrieval by explicitly requesting required attributes so `matchingRule` is returned after API behavior changed.
- Fixed check logic that flagged Autonomous Database Dedicated as non-compliant; this check now applies only to Autonomous Database Serverless. Resolves issue [200](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/200).

# January 22, 2026 Release Notes - 3.1.2
1. [Updates and Fixes](#3-1-1-fixes)

## <a name="#3-1-2-updates">Fixes and Updates</a>
Fixes:
- Fixed CIS Recommendation 1.4 password length policy to `>`. Resolves issue [193](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/193).
- Updated the help `-h` for the `--all-resources` flag to include information on the service limits check. Resolves issue [194](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/194).
- Updated CIS Recommendations 4.3, 4.4, 4.5, 4.6, 4.7, 4.8, 4.9, 4.10, 4.11, 4.12, and 4.18 to ensure they are enabled in the root compartment. Resolves issue [187](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/187).
Updates:
- Added additional fields to `raw_data_identity_users.csv`,`raw_data_identity_groups_and_membership.csv`, and `raw_data_identity_dynamic_groups.csv`.

# December 17 Release Notes - 3.1.1
1. [Identity Domain Performance Improvements](#3-1-1-identity-domains)
1. [SIEM Remediation Terraform Scripts](#3-1-1-siem)
1. [Updates and Fixes](#3-1-1-fixes)

## <a name="#3-1-1-identity-domains">Identity Domain Performance Improvements</a>
Parallelized __identity_read_users and __identity_read_groups_and_membership across Identity Domains to reduce runtime. Reduced calls to list_users by refactoring membership lookups and caching to lower execution time and 429 risk.

## <a name="#3-1-1-siem">SIEM Remediation Terraform Scripts</a>
Added Terraform code for SIEM remediation that can be used to set up SIEM integration from the OCI side. Configuration on the SIEM side is a separate task not covered by this Terraform code.

## <a name="#3-1-1-fixes">Updates and Fixies</a>
**Updates:**
- Added region/status to recommendations CIS 4.3 - 4.18 for missing events. Closes [173](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/173).
- Added UTC ISO‑8601 timestamps to debug output to aid traceability and support.

**Fixes:**
- Added missing regional signer for Log Search. Closes [184](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/184).
- Fixed `AttributeError: 'NoneType'` object has no attribute `upper` error. Closes [189](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/189).

**Documentation:**
- Fix broken README link.
- Remove “Default” from List Users output.
- Correct typos in remediations: “selct” → “select”.
- HTML item counter on exceptions.

# October 24 Release Notes - 3.1.0  
1. [Autonomous Database OBP Checks](#3-1-0-obp-adb)
1. [Governance OBP Checks](#3-1-0-obp-governance)
1. [Bring Your Own Compliance Mappings](#3-1-0-compliance-mappings)
1. [Terraform CIS Remediations](#3-1-0-terraform)
1. [Enhancements and Updates](#3-1-0-updates)
1. [Code Clean up](#3-1-0-code)

## <a name="#3-1-0-obp-adb">Autonomous Database OBP Checks</a>
Added five Oracle Best Practice (OBP) checks for Autonmous Database Shared.  
The checks include:
- ADB Databases enforces Mutual TLS authentication 
- ABD Databases in the tenancy are integrated with a security scanning tool
- ADB Database data is encrypted with a customer managed key
- ABD Databases have a contact listed
- ADB Database are have private endpoints into a customer managed VCN

## <a name="#3-1-0-obp-governance">Governance OBP Checks</a>
Added new OBP Governance checks and updates.
New checks:
- Checking for quota policies are use
- Visibility into OCI Limits over 80% (due to timing must run with `--all-resources`)
Updated checks:
- Budget check now ensures there is alerting on unexpected spending

## <a name="#3-1-0-compliance-mappings">Bring Your Own Compliance Mappings</a>
Created a unique identifier CIS recommendations and Oracle Best Practice checks. This allowed for externalization of the CIS OCI Benchmark recommendation to CIS v8 and CCCS Guard Rails into a seperate class.  This new design allows for customers to more easily cross walk from the CIS v8 to other compliance frameworks that are available from CIS. Center for Internet Security's mappings can be found here: [https://www.cisecurity.org/controls/resources?crc=other-security-frameworks](https://www.cisecurity.org/controls/resources?crc=other-security-frameworks). 

This provides functionality for issue: [164](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/164)

## <a name="#3-1-0-terraform">Terraform CIS Remediations</a>
The Terraform code for enabling many of the Logging and Monitoring recommendations, as well as some Oracle Best Practices like Budgets, has been updated to support the Terraform OCI Modules and moved to a new location: [/terraform-remediations/cis_oci_benchmark_logging_monitoring_remediation/](./terraform-remediations/cis_oci_benchmark_logging_monitoring_remediation/README.md).

## <a name="#3-1-0-updates">Enhancements and Updates</a> 
Enhancements:
- CIS 1.13 now excludes users with `is_federated` true to focus on local users. Closes issue: [180](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/180)
- CIS check 2.8 outputs now include the region in findings
- CIS compute checks 3.1 - 3.3 ignore `TERMINATED` instances. Closes issue: [177](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/177)
- CIS check 2.8 corrected to evaluate each whitelisted IP value (properly detects 0.0.0.0/0)
- Large Identity Domain groups (>10K members) no longer trigger list_group API failures. Closes issue: [179](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/179)
- HTML diagrams now include N/A and per-level compliance
- Added Identity Domain deeplink to checks 1.8 thru 1.11. Closes issue: [172](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/172)
- Added time_created to 1.10 – 1.12 outputs
- Add URL's in consolidated XSLX report. Closes issue: [174](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/174)

Updates:
- CIS remediation text for 2.5 updated to match CIS 3.0.0 guidance to clarify guidance
- CIS check 4.4 event type updated to `com.oraclecloud.identitycontrolplane.addidpgroupmapping` and `com.oraclecloud.identitycontrolplane.removeidpgroupmapping`. Closes issue: [181](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/181)
- CIS check 4.1 remediation corrected to `${iam.principal.name}` from `${iam.principal.names}`
- Updated FAQ for 401 errors related to where the ‘OracleIdentityCloudService’ domain is not replicated to all regions

## <a name="#3-1-0-code">Code Cleanup and Managaility Updates</a>
- Logic related to CIS recommendation checks is broken up into multiple methods related to the checks area
- Logic related to OBP recommendation checks is broken up into multiple methods related to the checks area
- Created a `__search_resource_in_region` method to reduce duplicate code
- Created `__create_client` method to centralize client creation and to reduce duplicate code
- Removed Network Topology logic and collection
- Linting fixes


#  July 16, 2025 Release Notes - 3.0.1
1. [Compliance Percentage Field](#3-0-1-percentage)
1. [Disable API Key Usage Check Flag](#3-0-1-disable-api-usage)
1. [Script Updates](#3-0-1-script-updates)
1. [Script Fixes](#3-0-1-script-fixes)

## <a name="#3-0-1-percentage">Compliance Percentage Field</a>
Added a *Compliance Percentage Per Recommendation* field in the *cis_summary_report.csv*.  The field is calculated by dividing the number of compliant items by the total number of items. For recommendations that pass/fail, for pass, it puts '100%'. For fail, it puts '0%'. For recommendations that are Not Applicable, it puts 'N/A'. 

## <a name="#3-0-1-disable-api-usage">Disable API Key Usage Check</a>
- Added a new flag, `--disable-api-usage-check,` which skips the OCI API Key usage in the last 45 days check, which is part of the recommendation *1.16 - Ensure OCI IAM credentials unused for 45 days or more are disabled.* The checking of passwords is not impacted.

## <a name="#3-0-0-script-updates">Fixes</a>
Updates:
- Updated --redact_output flag to --redact-output for consistency.
- Updated CIS check 1.4 to support tenancies with Identity Domains.
- Migrated CIS and OBP checks to use all_logs to support all log types. Closes [Issue 156](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/156).
- Updated CSV record column order for block volume and boot volume to be the same. Closes [Issue 170](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/170).
- Updated VCNs to include NSGs, SLs, and Subnets in the VCN structure and output. 
- Improved code readability of obp_checks by breaking it up into multiple functions.

## <a name="#3-0-0-script-fixes">Updates</a>

Fixes:
- Fixed CIS recommendation 4.2 to check that the subscription is active.
- Fixed CIS recommendation checks related to OCI Events to ensure the Event Rule is active.
- Fixed XLSX file not including PNG's [Issue 162](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/162).
- Fixed protocol check for ICMP to CIS recommendation 2.5 egress rules [Issue 168](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/168).
- Fixed Instance Principal not able to get the Identity domain data [Issue 169](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/169). 

#  May 23, 2025 Release Notes - 3.0.0
1. [CIS OCI Foundations 3.0.0 New Recommendations](#3-0-0-cis-new)
1. [CIS OCI Foundations 3.0.0 Updated Recommendations](#3-0-0-cis-updates)
1. [README Updates for CIS Compliance Script](#3-0-0-readme-update)
1. [Bug Fix](#3-0-0-script-fixes)

## <a name="#3-0-0-cis-new">CIS OCI Foundations 3.0.0 New Recommendations</a>
With the release of the CIS OCI Foundations Benchmark 3.0.0 the script has added the following new CIS recommendations:
- 1.16 - Ensure OCI IAM credentials unused for 45 days or more are disabled
- 1.17 - Ensure there is only one active API Key for any single OCI IAM user
- 4.18 -  Ensure a notification is configured for Local OCI User Authentication

## <a name="#3-0-0-cis-updates">CIS OCI Foundations 3.0.0 Updated Recommendations</a>
With the release of the CIS OCI Foundations Benchmark 3.0.0 the script has updated the following new CIS recommendation:
- 2.5 - Ensure the default security list of every VCN restricts all traffic except ICMP within VCN 

## <a name="#3-0-0-readme-update">README Updates for CIS Compliance Script</a>
As of May 2025, the **Terraform template** of the CIS Landing Zone is retired. The last release of CIS Landing Zone terraform is [Release 2.8.8](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/releases/tag/v2.8.8).

- Users looking for a deployment experience similar to CIS Landing Zone should now use [OCI Core Landing Zone](https://github.com/oci-landing-zones/terraform-oci-core-landingzone). OCI Core Landing Zone evolves CIS Landing Zone and complies with CIS OCI Foundations Benchmark 3.0.0. 
- Users looking for a deployment experience based on fully declarable and customizable templates should use the [Operating Entities Landing Zone](https://github.com/oci-landing-zones/oci-landing-zone-operating-entities) or the [OCI Landing Zones Modules](#modules) in the [OCI Landing Zones GitHub organization](https://github.com/oci-landing-zones).  

## <a name="#3-0-0-script-fixes">Script Fixes and Updates</a>
Updates:
- Network topology now runs as part of `--all-resources` flag instead of `--obp`
Fixes:
- Fixed an issue for CIS checks 1.5 and 1.6 an edge case where password history or password expiration is `None`
- Fixed an issue where the script fails to run in a tenancy with no compartments
- Fixed an issue with the compartment Deeplink for the Root compartment


#  March 4, 2025 Release Notes - 2.8.8
1. [Updates/Fixes to the CIS Compliance Script](#2-8-8-script-updates)
1. [README Upda

te](#2-8-8-readme-update)
## <a name="#2-8-8-script-updates">Updates/Fixes to the CIS Compliance Script</a>
- Fixes:
    - Fixed an issue for tenancies that do not have bucket logging enabled.
    - Fixed an issue for DB Password expiry check in tenancy's without Identity Domains.

## <a name="#2-8-8-readme-update">README Update for Core Landing Zone</a>
Updated a broken link and small grammar improvement.
**The compliance checker script is not impacted.**

    

#  February 27, 2025 Release Notes - 2.8.7
1. [README Update](#2-8-7-readme-update)
1. [Updates/Fixes to the CIS Compliance Script](#2-8-7-script-updates)
## <a name="#2-8-7-readme-update">README Update for Core Landing Zone</a>
Updated README to guide new Landing Zone adopters to the Core Landing Zone or the Operating Entities Landing Zone. 
**The compliance checker script is not impacted.**

## <a name="#2-8-7-script-updates">Updates/Fixes to the CIS Compliance Script</a>
- Updates:
    - Adding improved support for all OCI Service log types. This is the precursor to completing the feature request [156](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/156)  
- Fixes:
    - Fixed check "Ensure user IAM Database Passwords rotate within 90 days" from issue [155](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/155)
    - Fixed check "Ensure VCN flow logging is enabled for all subnets" from issue [149](https://github.com/oci-landing-zones/oci-cis-landingzone-quickstart/issues/149)
    - Fixed HTML report non-compliant issues text box being too large. 
    - Fixed check "Ensure Compute Instance Legacy Metadata service endpoint is disabled" level to `2`.
    

#  November 20, 2024 Release Notes - 2.8.6
1. [Updates/Fixes to the CIS Compliance Script](#2-8-6-script-updates)
## <a name="#2-8-6-script-updates">Updates/Fixes to the CIS Compliance Script</a>
- Updates:
    - Added tenancy ID to search query to improve multi-tenancy access
- Fixes:
    - Fixed release version in script

#  October 23, 2024 Release Notes - 2.8.5
1. [Updates/Fixes to the CIS Compliance Script](#2-8-5-script-updates)
1. [Updates to the Terraform](#2-8-5-terraform-updates)
1. [Documentation Updates](#2-8-5-general-updates)

## <a name="#2-8-5-script-updates">Updates/Fixes to the CIS Compliance Script</a>
- Updates
    - CIS Summary HTML report now has Dashboard Graphics. Showing overall CIS Recommendation Compliance and CIS Recommendation Compliance per Focus Area.
- Fixes:
    - Fixed a bug related to legacy DRGs with stale states creating exceptions
    - Minor HTML fixes to the CIS Summary report

## <a name="#2-8-5-terraform-updates">Updates/Fixes to the Terraform</a>
- Updated Network Admin Group IAM permissions for ZPR and OCI Network Firewall
    - Allow reading of ZPR namespaces, attributes, and configurations
    - Allow management of OCI Network Firewall
- Updated Security Admin Group IAM permissions for ZPR and OCI Network Firewall
    - Allow management of ZPR namespaces, attributes, and configurations
    - Allow use of OCI Network Firewall

## <a name="#2-8-5-general-updates">Documentation Updates</a>
- Updated README.md with the current CIS OCI Foundations Benchmark version 

#  July 26, 2024 Release Notes - 2.8.4
1. [CIS OCI Benchmark Logging and Monitoring Workload](#2-8-4-cis-workload)
1. [SIEM (Security information and event management) Workload](#2-8-4-siem-workload)
1. [Updates/Fixes to the CIS Compliance Script](#2-8-4-script-updates)
1. [Documentation Updates](#2-8-4-general-updates)

## <a name="#2-8-4-cis-workload">CIS OCI Benchmark Logging and Monitoring Workload</a>
The CIS OCI Benchmark Logging and Monitoring Workload adds the following to an existing OCI tenancy:
- Logging Monitoring and Alerting Events and Notifications as recommended by the CIS OCI Foundation Benchmark
- Enables Cloud Guard as recommended by the CIS OCI Foundations Benchmark
- Enables Budgets for Cloud Governance

## <a name="#2-8-4-siem-workload">SIEM (Security information and event management) Workload</a>
The workload can be used to partially set up SIEM integration from the OCI side for integration with SIEMs like Stellar Cyber, Splunk, or SIEMs that read from OCI Streams.

## <a name="#2-8-4-script-updates">Updates/Fixes to the CIS Compliance Script</a>
**Fixes**
- Fixed issue on 4.15, “Ensure a notification is configured for Oracle Cloud Guard problems detect” check, which defaulted to True

**Updates**
- Updated CIS recommendation 4.3 - 4.12 to ensure event notifications are created in all OCI subscribed regions.

## <a name="#2-8-4-general-updates">Documentation Updates</a>
- Logo Updated.
- Updated README.md, CONTRIBUTING.md, and LICENSE.txt files.
- Added SECURITY.md file.

#  June 7, 2024 Release Notes - 2.8.3
1. [Cloud Guard Detector and Security Zones Rules Mapped to CIS OCI Benchmark 2.0.0](#2-8-3-mapping-updates)
1. [Updates/Fixes to the CIS Compliance Script](#2-8-3-script-updates)
1. [Updates/Fixes to the Terraform](#2-8-3-terraform-updates)


## <a name="#2-8-3-mapping-updates">Cloud Guard Detector and Security Zones Rules Mapped to CIS OCI Benchmark 2.0.0</a>
The CIS OCI Benchmark mapping in the [compliance-script.md](./compliance-script.md) now maps to Cloud Guard Detectors and Security Zone Rules.

## <a name="#2-8-3-script-updates">Updates/Fixes to the CIS Compliance Script</a>
**Fixes**
- Fixed numbering issue for Logging and Monitoring checks 4.3 - 4.12.
- Fixed to Auditor policy documented in the [compliance-script.md](./compliance-script.md) to support running OBP checks.
- Fixed language for observations and error messages.

**Updates**
- Reduced code associated with ADB collection function.
- Added additional debugging statements.

## <a name="#2-8-3-terraform-updates">Updates/Fixes to the Terraform</a>
**Updates**
- Updated to Auditor policy to align with the [compliance-script.md](./compliance-script.md) update.
- Updated Network and Database Admins with permissions to include repo management.

#  April 18, 2024 Release Notes - 2.8.2
1. [New OBP for Certificate Service Certificate Expiration](#2-8-2-certificate-check)
1. [OCI CIS Landing Zone Oracle Access Governance Support](#2-8-2-oag-support)
1. [Updates/Fixes to the Terraform](#2-8-2-terraform-updates)
1. [Updates/Fixes to the CIS Compliance Script](#2-8-2-script-updates)

## <a name="#2-8-2-certificate-check">New OBP for Certificate Service Certificate Expiration</a>
A new Oracle Best Practice (OBP) check scans certificates stored in the [OCI Certificate Service](https://docs.oracle.com/en-us/iaas/Content/certificates/overview.htm) and finds those that will expire in under 30 days.  This check will help customers prevent unintended outages for OCI Services using certificates stored in the certificate service that expires before causing connectivity errors.

## <a name="#2-8-2-oag-support">OCI CIS Landing Zone Oracle Access Governance Support</a>
The OCI CIS Landing Zone enables accelerated [Oracle Access Governance (OAG)](https://www.oracle.com/security/cloud-security/access-governance/) deployment.  The policies and groups required for OAG are created and aligned with the OCI CIS Foundations Benchmark.  To deploy OAG using the CIS Landing Zone, review the Oracle Access Governance section under Governance in the [Deployment Guide](./DEPLOYMENT-GUIDE.md).

## <a name="#2-8-2-terraform-updates">Updates/Fixes to the Terraform</a>
**Fixes**
- Fixed the issue when deploying the CIS Landing Zone to other [realms](https://docs.oracle.com/en-us/iaas/Content/General/Concepts/regions.htm). [Issue 140](https://github.com/oracle-quickstart/oci-cis-landingzone-quickstart/issues/140)

## <a name="#2-8-2-script-updates">Updates/Fixes to the CIS Compliance Script</a>
**Updates**
- Added support to override `https://cloud.oracle.com` in deep link URLs in CSV reports with a customer provided deep link URL using the `--deeplink-url-override` argument.  This provides support for other [realms](https://docs.oracle.com/en-us/iaas/Content/General/Concepts/regions.htm).  The following `--deeplink-url-override https://console.us-langley-1.oraclegovcloud.com` will support OC2's Ashburn region.
- Added new actions attribute to OCI Event records.
- Added new compliance checking script FAQ item. 

#  March 25, 2024 Release Notes - 2.8.1
1. [Updates/Fixes to the CIS Compliance Script](#2-8-1-script-updates)

## <a name="#2-8-1-script-updates">Updates/Fixes to the CIS Compliance Script</a>
**Updates:**
- Added flag `--report-prefix` to allow unique files for better baseline comparison.
- Improved performance in querying Identity Domains users’ API keys.
- Improved Identity Domains checking for federated users by using is_federated flag.
- Added Deep Link with Identity Domain name to user, group, and dynamic group records.
- The audit configuration check has been removed because it is no longer in the benchmark.
- Boot Volume resources were added to the check 6.2 resources in the root compartment.

**Fixes:**
-	Handling KMS keys with date issues.
-	Removed duplication of Identity Groups for Identity Domains.
-	Consistency and commenting updates.


#  February 23, 2024 Release Notes - 2.8.0
1. [Updates for CIS OCI Benchmark 2.0.0](#2-8-0-cis-2-updates)
1. [Compliance Checker Script Update for Identity Domains](#2-8-0-cis-2-iddomains)
1. [Updates/Fixes to the CIS Compliance Script](#2-8-0-script-updates)
1. [Readme Updates](#2-8-0-readme-updates)


## <a name="#2-8-0-cis-2-updates">Updates for CIS OCI Benchmark 2.0.0</a>
On January 4th, 2024 the [CIS Oracle Cloud Infrastructure Foundations Benchmark 2.0.0](https://www.cisecurity.org/benchmark/oracle_cloud) was published.  To align to this new release the compliance checking script has updated the numbering and added the following new checks:
- Compute checks for secure boot, IMDSv2, and in-transit encryption enabled
- Logging and Monitoring Check added to ensure there is a notification for Cloud Guard events
- IAM check for Database Password rotation
In addition, the CIS OCI Benchmark to CIS Landing Zone Architecture Mapping table and architecture where updated to align to the updated benchmark.

## <a name="#2-8-0-cis-2-iddomains">Compliance Checker Script Update for Identity Domains</a>
To align with the migration from OCI tenancies to those without Identity Domains to those with Identity Domains.  All IAM checks have been updated to search all Identity Domains in a tenancy.  Checks that were updated are:
- 1.4   Ensure IAM password policy requires minimum length of 14 or greater
- 1.5   Ensure IAM password policy expires passwords within 365 days
- 1.6	Ensure IAM password policy prevents password reuse
- 1.7   Ensure MFA is enabled for all users with a console password
- 1.8   Ensure user API keys rotate within 90 days or less
- 1.9   Ensure user customer secret keys rotate within 90 days or less
- 1.10  Ensure user auth tokens rotate within 90 days or less
- 1.11  Ensure user IAM Database Passwords rotate within 90 days
- 1.12  Ensure API keys are not created for tenancy administrator users
- 1.13  Ensure all OCI IAM user accounts have a valid and current email address
- 1.14  Ensure Instance Principal authentication is used for OCI instances, OCI Cloud Databases and OCI Functions to access OCI resources.

## <a name="#2-8-0-script-updates">Updates/Fixes to the CIS Compliance Script</a>
**Fixes:**
    - Check *Ensure customer created Customer Managed Key (CMK) is rotated at least annually.* was updated to check current key version instead of key creation date.
    - Updated checks 1.6, 1.5, 6.2 totals to prevent negative numbers.
    - Resolved case sensitivity issue relating to policy check for `"PSM-root-policy"`.
**Updates:**
    - Added a new item to the FAQ.

## <a name="#2-8-0-readme-updates">Readme Updates</a>
The README.md was updated to add a click to deploy option for the EU Sovereign regions. Closing [issue 136](https://github.com/oracle-quickstart/oci-cis-landingzone-quickstart/issues/136)

#   January 5, 2024 Release Notes - 2.7.1
1. [Links to Deploy in Non-commercial Regions](#2-7-1-deploy-links)
1. [Terraform Updates](#2-7-1-tf-updates)
1. [Script Updates](#2-7-1-script-updates)

## <a name="#2-7-1-deploy-links">Links to Deploy in Non-commercial Regions</a>
Links have been added to [README.md](./README.md) allowing the initiation of Terraform deployments in **non-commercial** regions through OCI Resource Manager service. The existing "Deploy to Oracle Cloud" button is unchanged, initiating deployments to commercial regions only. Use the links when deploying to Gov cloud.

## <a name="2-7-1-tf-updates">Terraform Updates</a>
**config module**
* *tenancy_ocid*, *user_ocid* and *region* variables are now hidden in [generic_workload_compartments](./workloads/generic_workload_compartments/) RMS UI.
* IAM policies have been added to allow OKE clusters deployment with NPN (Native Pod Networking) and split compartment topology (i.e., networking in Network compartment and cluster in AppDev compartment).
* Tenancy wide audit logs for Service Connector Hub are now collected using "_Audit_Include_Subcompartment" construct instead of explicitly looping through all tenancy compartments. 

**pre-config module**
* Auditor grants in pre-config module aligned with auditor grants in config module.

## <a name="2-7-1-script-updates">Script Updates</a>
- Fixes:
    - Added additional error handling in `__search_resources_in_root_compartment` to resolve [issue 134](https://github.com/oracle-quickstart/oci-cis-landingzone-quickstart/issues/134).

#   November 17, 2023 Release Notes - 2.7.0
1. [CIS Compliance Script Gets Network Topology](#2-7-0-script-network-topology)
1. [CIS Compliance Script Gets All Resources](#2-7-0-script-all-resources)
1. [Landing Zone Architecture to CIS OCI Benchmark Documentation](#2-7-0-terraform-mapping)
1. [Terraform Updates](#2-7-0-tf-updates)

## <a name="#2-7-0-script-network-topology">CIS Compliance Script Gets Network Topology</a>
The CIS compliance Script now queries the [OCI Network Visualizer](https://docs.oracle.com/en-us/iaas/Content/Network/Concepts/network_visualizer.htm) to download a text version of the tenancy's network topology in JSON and PKL file format.  This feature is run using the `--obp --raw` flags or the `all-resources` flag. 

## <a name="#2-7-0-script-all-resources">CIS Compliance Script Gets All Resources</a>
The CIS compliance Script now uses the [Search](https://docs.oracle.com/en-us/iaas/Content/Search/Concepts/queryoverview.htm#Overview_of_Search) service to query all available resources in a tenancy. The data returned is in a JSON file and is limited to resource types supported by Search and the fields for each resource are limited to the additional details available to the Search service.  This feature is run using the `--all-resources` flag.

## <a name="#2-7-0-terraform-mapping">Landing Zone Architecture to CIS OCI Benchmark Documentation</a>
The [CIS OCI Benchmark to CIS Landing Zone Architecture Mapping](cis-architecture-mapping.md) document details how the OCI CIS Landing Zone configuration aligns with the CIS Benchmark v1.2.

## <a name="2-7-0-tf-updates">Terraform Updates</a>
**config module**
* Existing dynamic groups can now be selected in Resource Manager UI.
* All IAM remote modules have been pinned to version 0.1.7. If you are managing the Landing Zone with terraform CLI, make sure to run *terraform init -upgrade* when adopting this release.
* **Bug fix**: when extending Landing Zone to another region, groups were being processed and an "invalid index" error generated during *terraform plan*. With this fix, groups are no longer processed when extending the Landing Zone. 
* **Bug fix**: when running Landing Zone config as a user with limited permissions, service policies were being processed and failing during *terraform apply* due to insufficient permissions. With this fix, service policies are no longer processed when running config as a user with limited permissions.

**pre-config module**
* Storage admin group has been added.
* Existing provisioning group can now be selected in Resource Manager UI.
* Policies for dynamic groups have been removed, as they can be managed in the config module.
* Ability to use existing dynamic groups has been removed, as the feature is already present in the config module.
* *deploy_dynamic_groups* variable added, set to true by default. If reusing existing dynamic groups is needed, set this variable to false and select the existing dynamic groups in the config module.

#   October 6, 2023 Release Notes - 2.6.5
1. [CIS Compliance Script Updates](#2-6-5-script-updates)
1. [Terraform Quick Start Updates](#2-6-5-quickstart-updates)
1. [Terraform Workloads Updates](#2-6-5-workload-updates)

## <a name="2-6-5-script-updates">Updates to the CIS Compliance Script</a>
Updates:
    - Added debugging Identity Groups collection

## <a name="2-6-5-quickstart-updates">Terraform Quick Start Updates</a>
Updates:
- Compartments management has been pinned to Compartments module v0.1.6.

## <a name="2-6-5-workload-updates">Terraform Quick Start Updates</a>
Updates:
    - Generic Workloads outputs compartments created
Fixes:
- Dynamic Group AppDev

#   September 18, 2023 Release Notes - 2.6.4
1. [CIS Compliance Script Adds Identity Domains](#2-6-4-identity-domains)
1. [Updates to the CIS Compliance Script](#2-6-4-script-updates)
1. [Workload Expansion Terraform for Quick Start](#2-6-4-workload-updates)

## <a name="2-6-4-identity-domains">CIS Compliance Script Adds Identity Domains</a>
CIS compliance checking scripts adds collection of Identity Domains password policy.  This allows the compliance checking script to access CIS recommendation 1.5 Ensure IAM password policy expires passwords within 365 days and recommendation 1.6 Ensure IAM password policy prevents password reuse.

## <a name="2-6-4-script-updates">Updates to the CIS Compliance Script</a>
- Updates:
    - Improved navigation for CIS Summary Report HTML
    - Added `error_report.csv` for errors when collection OCI resources
- Fixes:
    - Improved OCI logging error handling
    - Fixed compliance for Storage Admin policies for CIS recommendation 1.14 Ensure storage service-level admins cannot delete resources they manage

## <a name="2-6-4-workload-updates">Workload Expansion Terraform for Quick Start</a>
The terraform code in this folder expands an existing CIS Landing Zone deployment.  It does this by adding one or more workload compartment(s) in the AppDev compartment and, optionally, the associated OCI IAM groups, dynamic groups, and OCI IAM policies to manage OCI resources in the workload compartment. For more information please see the [readme.md](./workloads/generic_workload_compartments/readme.md)

#   September 4, 2023 Release Notes - 2.6.3
1. [Fixes to the CIS Compliance Script](#2-6-3-script-fixes)
1. [Updates to the CIS Compliance Script](#2-6-3-script-updates)
1. [Updates to Terraform Template](#2-6-3-terraform-updates)

## <a name="2-6-3-script-fixes">Fixes to the CIS Compliance Script</a>
Fixes:
- Index of out range exception in obp checks for subnets and buckets in some exceptional cases.
- No budget returned if script executed from non-home region in Cloud Shell. Budgets are now returned in all cases.

## <a name="2-6-3-script-updates">Updates to the CIS Compliance Script</a>
Updates:
- Event types added to remediation in HTML report for check 3.13.
- All OCI groups are now returned in raw output, including groups with no users.
- Databases in "UNAVAILABLE" state are no longer returned in check 2.8.

## <a name="2-6-3-terraform-updates">Updates to Terraform Template</a>
Updates:
- Existing groups can now have spaces in their names. Useful when referring to synchronized groups from external identity providers, where spaces are allowed in group names.
- Variables for existing groups (*existing_xxxxx_admin_group_name*) can be assigned multiple groups. Feature only available through Terraform CLI. Not available in OCI Resource Manager.
- *network_admin_email_endpoints* and *security_admin_email_endpoints* variables now enforce non-emptiness in Terrafom CLI.

#   August 8, 2023 Release Notes - 2.6.2
1. [Fixes to the CIS Compliance Script](#2-6-2-script-fixes)
1. [Updates to the CIS Compliance Script](#2-6-2-script-updates)
1. [Updates to the Readme](#2-6-2-readme-updates)


## <a name="2-6-2-script-updates">Updates to the CIS Compliance Script</a>
Updates:
- Added Service Connector Hub ID and Name to OBP Best practices for VCN Flow Logs and Object Storage Buckets
- Alert users when the cis_reports.py is not run in home region which can impact budgets collection

## <a name="2-6-2-script-fixes">Fixes to the CIS Compliance Script</a>
Fixes: 
- Updated CIS 2.8 check updated to exclude ADB-S that are in a VCN but not attached to Network Security Group.  Closes issue [#105](https://github.com/oracle-quickstart/oci-cis-landingzone-quickstart/issues/105)
- Cleaned up 1900+ Flake8 

## <a name="2-6-2-readme-updates">Updates to the Readme</a>
Updates:
- Removed team section
- Added the CIS Terraform Modules Section


#   July 26, 2023 Release Notes - 2.6.1
1. [Updates to Terraform Template](#2-6-1-tf-updates)
1. [Documentation Updates](#2-6-1-doc-updates)
1. [Fixes to the CIS Compliance Script](#2-6-1-script-fixes)

## <a name="2-6-1-tf-updates">Updates to Terraform Template</a>
Fixes:
- Fixed a defect where missing exainfra admin group name in grants was causing policies creation to fail.

Updates:
- Set Terraform version upper bound to *< 1.3.0* in [provider.tf](./config/provider.tf).

## <a name="2-6-1-doc-updates">Documentation Updates</a>
Updates:
- Added link to CIS Landing Zone Quick Start Live Lab in [README.md](./README.md).

## <a name="2-6-1-script-fixes">Fixes to the CIS Compliance Script</a>
Fixes:
- CIS check 2.8 now skips autonomous database in the UNAVAILABLE state

#   July 14, 2023 Release Notes - 2.6.0
1. [Updates to Terraform Template](#2-6-0-tf-updates)

## <a name="2-6-0-tf-updates">Updates to Terraform Template</a>
Updates:
- IAM resources, including compartments, groups, dynamic groups and policies are now managed with new remote modules, available in https://github.com/oracle-quickstart/terraform-oci-cis-landing-zone-iam. The old local IAM modules are still kept in this repository.
- IAM policies can now be created based on metadata associated to compartments. This is an alternative way of managing policies, enabled by the [new IAM policy module](https://github.com/oracle-quickstart/terraform-oci-cis-landing-zone-iam/tree/main/policies). In this approach, the grants to resources belonging to a specific compartment are combined into a single policy that is attached to the compartment itself. This differs from the existing approach, where grants are combined per grantee and attached to the enclosing compartment. This alternative way is enabled by **Enable template policies?** checkbox (if using OCI Resource Manager) or by the **enable_template_policies** variable (if using Terraform CLI). The existing approach of deploying policies remains the default.
- Some policy grants have been updated, allowing admin groups to manage keys in their own compartments using the OCI Vault in the Security Compartment and deploy private endpoints in Network compartment. Additionally, some grants have been consolidated into a single grant with a comma-separated list of group principals. Service policies have been consolidated into a single policy with the new name *${var.service_label}-services-policy*.
- Deploying with an enclosing compartment becomes the default. Users who deploy without an enclosing compartment should unset **Use an enclosing compartment?** checkbox (if using OCI Resource Manager) or set **use_enclosing_compartment** variable to false (if using Terraform CLI).
- Quick Start release number added to cis-landing-zone freeform tag.
- Application Information tab is now enabled in OCI Resource Manager, displaying basic information about the stack and outputs of latest Terraform apply.


#   June 29, 2023 Release Notes - 2.5.12
1. [Fixes to the CIS Compliance Script](#2-5-12-script-fixes)

## <a name="2-5-12-script-fixes">Fixes to the CIS Compliance Script</a>
Fixes:
- Fixed a logic issue for Security Lists and Network Security Groups with source ports but no destination ports
- Removed Deeplink from Exception handling when reading object storage buckets
- OBP check for budgets now verifies that there is budget with an alert for the root compartment


#   June 20, 2023 Release Notes - 2.5.11
1. [Performance update to the CIS Compliance Script](#2-5-11-script-performance)
1. [Summary Data update to the CIS Compliance Script](#2-5-11-script-updates)
1. [Fixes to the CIS Compliance Script](#2-5-11-script-fixes)

## <a name="2-5-11-script-performance">Performance update to the CIS Compliance Script</a>
Migrate the querying of resources to Resource Search (a module within Oracle’s API).  By using Resource Search, compartment iterations for listing items are ignored.  For items that require more detailed information than Resource Search returns, only those compartments are queried.  This migration reduces script execution time by 8 times.

## <a name="#2-5-11-script-updates">Updates to the CIS Compliance Script</a>
The CIS Summary report CSV adds two new columns **Compliant Items**, which represents the number of resources that are aligned to that recommendation, and **Total** which is the total number of that resource in tenancy. The **Total** column is also in the screen output.

## <a name="#2-5-11-script-fixes">Fixes to the CIS Compliance Script</a>
Fixes
- Updated the CIS checks 2.1, 2,2, 2.3, and 2.4 to detect Security Lists and Networks Security Groups that allow egress access to ports 22 or 3389 via allowing all protocols, all ports, or using port ranges.
- Updated CIS Check 2.5 to only look at Default Security Lists.


#   May 12, 2023 Release Notes - 2.5.10
1. [Support for Security Tokens in the CIS Compliance Script](#2-5-10-script-updates)
1. [Terraform Template Updates](#2-5-9-tf-updates)

## <a name="2-5-10-script-updates">Support for Security Tokens in the CIS Compliance Script</a>
New:
- Added support of Security Tokens for script authentication courtesy of Dave Knot ([dns-prefetch](https://github.com/dns-prefetch)).  For usage example, go to the [compliance-script.md](https://github.com/oracle-quickstart/oci-cis-landingzone-quickstart/blob/main/compliance-script.md) and review the **Executing on a local machine via Security Token (oci session authenticate)** example. For more information on security tokens: [https://docs.oracle.com/en-us/iaas/Content/API/SDKDocs/clitoken.htm](https://docs.oracle.com/en-us/iaas/Content/API/SDKDocs/clitoken.htm)

## <a name="2-5-10-tf-updates">Terraform Template Updates</a>
Fixes:
- Security rule added for ICMP in Exadata CS security lists, allowing for the initiation of ICMP requests to hosts in the VCN. Changes in [net_exacs_vcns.tf](./config/net_exacs_vcns.tf).
- VSS targets are now created when the Landing Zone is extended to a new region. Changes in [vss.tf](./config/vss.tf).

#   April 26, 2023 Release Notes - 2.5.9
1. [Terraform Template Updates](#2-5-9-tf-updates)

## <a name="2-5-9-tf-updates">Terraform Template Updates</a>
Updates:
- Security Zone is enabled only if an enclosing compartment is used. Changes in [security_zones.tf](./config/security_zones.tf).
- Network event types updated for local peering gateway and service gateway: only event types ending with ".end" are captured. Changes in [mon_notifications.tf](./config/mon_notifications.tf).

#   April 17, 2023 Release Notes - 2.5.8
1. [Compliance Checking Script Updates](#2-5-8-script-updates)
1. [Terraform Template Updates](#2-5-8-tf-updates)

## <a name="2-5-8-script-updates">CIS Compliance Script Updates</a>
Updates:
- Updated CIS rule 1.7 to exclude OCI IAM Local Users that are service accounts.  A service account is a OCI IAM Local user that does not have *Local Password* as a *User Capabilities.*  
- Support validated on OCI SDK 2.97.0.
Fixes:
- Improved error handling for Event Rules with no conditions.

## <a name="2-5-8-tf-updates">Terraform Template Updates</a>
- Compartment level service policies no longer created when extending Landing Zone to new region.
- VSS and Vault resources now dependent on service policies. 

#   April 04, 2023 Release Notes - 2.5.7
1. [Exadata Events Fix](#2-5-7-exadata-events-fix)
1. [Compliance Checking Script Updates](#2-5-7-script-updates)

## <a name="2-5-7-exadata-events-fix">Exadata Events Fix</a>
- Exadata events handled with jsonencode function in [mon_notifications.tf](./config/mon_notifications.tf).

## <a name="2-5-7-script-updates">CIS Compliance Script Updates</a>
Updates:
- Added optionality to the NSG deep_link incase the link is less than 254 characters.
- Updated Release version and date.

Fixes:
- Fixed console output formatting for CIS Summary report.



#   March 24, 2023 Release Notes - 2.5.6
1. [Compliance Checking Script Updates](#2-5-6-script-updates)

## <a name="2-5-6-script-updates">CIS Compliance Script Updates</a>
Updates:
- Added egress rules to Security Lists and Network Security Groups.
- Added DRG Upgrade status as *Upgrade_status* to the `raw_data_network_drgs.csv` file.

Fixes:
- For CIS Recommendations 1.5 and 1.6 now show *Not Applicable* instead of *Yes* or *No* as this is not yet checked by the script.
- Removed filenames for findings with zero findings from the `cis_summary_report.csv` and `cis_html_summary_report.html` reports.

#   March 2, 2023 Release Notes - 2.5.5
1. [OCI IAM Policy Fix for Database Admin Group](#2-5-5-adb-policy-fix)
1. [OCI IAM Service Policy Update](#2-5-5-oci-iam-service-policy)
1. [Enhanced HTML CIS Summary Report](#2-5-5-html-cis-summary)
1. [Compliance Checking Script Updates](#2-5-5-script-updates)


## <a name="2-5-5-adb-policy-fix">OCI IAM Policy Fix for Database Admin Group</a>
Updated OCI IAM policies attached to the Database Admin Group to support deploying ADBs in private subnets. Policy is based on documentation [here](https://docs.oracle.com/en-us/iaas/autonomous-database-shared/doc/iam-private-endpoint-configure-policies.html).

## <a name="2-5-5-oci-iam-service-policy">OCI IAM Service Policy Update</a>
Added an OCI IAM policy to allow OCI services File Storage Service, Object Storage Service, Oracle Kubernetes Engine, Streaming and Block Storage to encrypt data using keys in the OCI Vault in the Security Compartment. 

## <a name="2-5-5-html-cis-summary">Enhanced HTML CIS Summary Report</a>
The HTML CIS Summary report from the CIS compliance checking script has a significantly updated look and feel.

## <a name="2-5-5-script-updates">CIS Compliance Script Updates</a>
- The CIS compliance checking script has added user capabilities to OCI IAM user collection.  These attributes are only available in the `raw_data_identity_users.csv` file.
- Enhanced exception handling for Oracle Best Practice checks.


#   February 10, 2023 Release Notes - 2.5.4
1. [Improved CIS 3.7 and 3.13 Checks](#2-5-4-cis-logic)

## <a name="2-5-4-cis-logic">Improved CIS 3.7 and 3.13 Checks</a>
The CIS Compliance checking script checks for Logging and Monitoring 3.7: *Ensure a notification is configured for IAM policy changes* and Logging and Monitoring 3.13: *Ensure a notification is configured for changes to route tables* has been improved to reduce false positives.

#   February 1, 2023 Release Notes - 2.5.3
1. [HTML CIS Summary Report](#2-5-3-script-html)
1. [Resource Deep Links in CSV](#2-5-3-deep-link)
1. [Improved CIS IAM 1.1 Check](#2-5-3-cis-logic)

## <a name="2-5-3-script-html">HTML CIS Summary Report</a>
The CIS Compliance checking script now outputs an HTML summary report.  The summary report includes additional information from the [CIS OCI Benchmark v1.2](https://www.cisecurity.org/benchmark/oracle_cloud) plus a link to the finding's CSV file.

## <a name="2-5-3-deep-link">Resource Deep Links in CSV</a>
The CIS Compliance checking script CSV reports have a new field `deep_link` which contains a clickable link to the resource in the OCI Console. 

## <a name="2-5-3-cis-logic">Improved CIS IAM 1.1 Check</a>
The CIS Compliance checking script check for Identity and Access Management 1.1: *Ensure service level admins are created to manage resources of particular service* has been improved to reduce false positives. 

#  January 26, 2023 Release Notes - 2.5.2
1. [Service Connector Hub Improvements](#2-5-2-sch-improvements)
1. [CIS Level Setting Updates](#2-5-2-cis-level)

## <a name="2-5-2-sch-improvements">Service Connector Hub Improvements</a>
Service Connector Hub functionality has been improved with the following:
- Audit logs from all tenancy compartments are now captured.
- Support for Logging Analytics as target. With this update, the following targets are supported: Object Storage, Streaming, Functions and Logging Analytics.

## <a name="2-5-2-cis-level">CIS Level Setting Updates</a>
Following updates were made regarding the CIS Level setting (*cis_level* variable):
- Setting *cis_level* variable to "2" is enough for OCI Vault creation. Previously, the OCI Vault creation would also require a bucket and no provided existing vault.
- Write logs for buckets are only created if *cis_level* variable is set to "2". Previously, bucket write logs were not impacted by CIS Level setting.


#  December 16, 2022 Release Notes - 2.5.1
1. [CIS Compliance Script fixes](#2-5-1-script-update)
1. [Improved Terraform Windows Support](#2-5-1-terraform-windows)

## <a name="2-5-1-script-update">CIS Compliance Script fixes</a>
The CIS Compliance Checking script [.cis_reports.py](./scripts/cis_reports.py) has had the following fixes:
- Fixed consolidated xlsx file generation on Windows command line and Powershell.
- Converted from positional arguments in OCI API calls to named arguments.

## <a name="2-5-1-terraform-windows">Improved Terraform Windows Support</a>
Fixed support for deploying terraform via Windows. Closes [Issue](https://github.com/oracle-quickstart/oci-cis-landingzone-quickstart/issues/61).

#  December 05, 2022 Release Notes - 2.5.0
1. [OCI Best Practices Checks Added to CIS Compliance Script](#2-5-0-script-update)
1. [Cloud Guard Improvements](#2-5-0-cloud-guard-improvements)

## <a name="2-5-0-script-update">OCI Best Practices Checks Added to CIS Compliance Script</a>
The CIS Compliance Checking script [.cis_reports.py](./scripts/cis_reports.py) has had the following enhancements:
- CIS compliance checking script has added checking for OCI Best Practices (OBP).  The following OCI Best Practices in your tenancy:
    - Aggregation of OCI Audit compartment logs, Network Flow logs, and Object Storage logs are sent to Service Connector Hub in all regions
    - A Budget for cost track is created in your tenancy
    - Network connectivity to on-premises is redundant 
    - Cloud Guard is configured at the root compartment with detectors and responders 
    
- Redaction of OCIDs before data is written to CSVs using the `--redact` flag.  This uses a sha256 hashes of OCID to maintain OCID consistency across files.
- Reduced script runtime by synchronously reading OCI resources.
- CSV files will be consolidated into a single XLSX file if the python3 environment has `xlsxwriter` installed.  

See [compliance-script.md](./compliance-script.md#usage) for usage.

## <a name="2-5-0-cloud-guard-improvements">Cloud Guard Improvements</a>
Cloud Guard module has been updated with the following features:
- Cloud Guard resources creation made optional, based on *enable_cloud_guard* input variable. Cloud Guard is enabled by default.
- Support for cloned detector and responder recipes, based on *enable_cloud_guard_cloned_recipes* input variable. By default, for keeping backwards compatibility, the module uses Oracle managed recipes.
- Support for customer provided reporting region. If reporting region is not provided, the module defaults to home region.
- Resource Manager user interface reflects above changes.

See [Cloud Guard variables](./VARIABLES.md#cloud-guard-variables) for details.

#  October 28, 2022 Release Notes - 2.4.3
## Bug Fixes
- Arch Center tag module conditioned to Landing Zone not being extended. Fix in [mon_tags.tf](./config/mon_tags.tf).
- CIS Compliance checking script was looking for attributes not available in list analytics and list integrations instances API calls. 
#  October 14, 2022 Release Notes - 2.4.2
1. [Compliance Checking Supports Custom OCI Config File Location](#2-4-2-script-config-file)
1. [Custom Security Zone policies support for all OCI realms](#2-4-2-sz-all-realms)
1. [Bug fixes](#2-4-2-bug-fixes)

## <a name="2-4-2-script-config-file">Compliance Checking Supports Custom OCI Config File Location</a>
The Compliance checking script adds a new flag `-c` that takes the location of an OCI config file. This flag allows users to specify which OCI config file to use instead of using the one in the default location (`~/.oci/config`).

## <a name="2-4-2-sz-all-realms">Custom Security Zone policies support for all OCI realms</a>
Custom Security Zone policies are now supported by CIS Landing Zone in all OCI realms where Custom Security Zones are available.

## <a name="2-4-2-bug-fixes">Bug Fixes</a>
- Incorrect *backups* resource-type replaced by *db-backups* for database admin grants in [iam_policies.tf](./config/iam_policies.tf).
- Event types fixed for Exadata Cloud Service in [mon_notifications.tf](./config/mon_notifications.tf).

# September 16, 2022 Release Notes - 2.4.1
1. [Compliance Checking Report Identity Domain Fix](#2-4-1-script-fix)

## <a name="2-4-1-script-fix">Compliance Checking Report Identity Domain Fix</a>
Until this update, a user in the CIS Landing Zone Auditor group would not have been able to successfully run the compliance checking script in tenancies with Identity Domains.  The reason is tenancies with Identity Domains require elevated privileges to check the tenancies password policy.  With release 2.4.1 if the user doesn't have permissions to check password policy the script will continue running and just print an alert.

# September 09, 2022 Release Notes - 2.4.0
1. [Terraform Requirements](#2-4-0-tf-reqs)
1. [CIS OCI Benchmark Configuration Profiles](#2-4-0-cis-level)
1. [Custom Security Zones](#2-4-0-csz)
1. [Service Connector Hub Improved Configuration](#2-4-0-sch-update)
1. [Vulnerability Scanning Improved Configuration](#2-4-0-vss-update)
1. [Application Bucket Improved Configuration](#2-4-0-appdev-bucket-update)
1. [Data Safe Permissions](#2-4-0-datasafe-perms)

## <a name="2-4-0-tf-reqs">Terraform Requirements</a>
**The Terraform features in this release and future releases of the CIS Landing Zone will require Terraform binary 1.1.0 or higher**, where the *moved* block feature is available. The *moved* block provides a transparent way for preserving backwards compatibility in face of required code changes. We have consolidated all *moved* blocks in [moved.tf](./config/moved.tf). For details on this feature, please see: [Terraform's documentation on refactoring](https://www.terraform.io/language/modules/develop/refactoring).

## <a name="2-4-0-cis-level">CIS OCI Benchmark Configuration Profiles</a>
CIS Landing Zone introduces the ability to choose the CIS OCI configuration profile defined in the Benchmark. 

When deploying CIS Landing Zone, users can now specify the CIS configuration profile level using the variable *cis_level* and it defines the configuration of some Landing Zone managed resources. For this release, the affected resources are Object Storage Buckets and Security Zones. The *cis_level* setting drives how buckets are encrypted and the minimum set of policies in a Security Zone.

## <a name="2-4-0-csz">Security Zones</a>
CIS Landing Zone adds to the overall tenancy security posture with the support for [Security Zones](https://docs.oracle.com/en-us/iaas/security-zone/using/security-zones.htm). Landing Zone users can now enable Security Zones for Landing Zone managed compartments and specify which policies to apply. These policies are the preventive controls that make sure a tenancy stays within the defined track as it evolves over time.  

Aligning with the [CIS OCI Benchmark Configuration Profile](#2-4-0-cis-level) feature, if *cis_level* is set to 1, the provided Security Zone policies are aligned to the CIS OCI Benchmark configuration profile Level 1. If *cis_level* is set to 2, the provided Security Zone policies are aligned to the CIS OCI Benchmark configuration profile Level 2. Below are the Security Zone policies to configuration profile level.

| CIS Recommendation | CIS Level | Security Zone Policy Name               | Security Zone Policy Description                                                                                                                                               |
| ------------------ | --------- | --------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 4.1.1              | 1         | deny public\_buckets                    | Object Storage buckets in a security zone can't be public.                                                                                                                     |
| 2.8.0              | 1         | deny db\_instance\_public\_access       | Databases in a security zone can't be assigned to public subnets. They must use private subnets.                                                                               |
| 4.2.1              | 2         | deny block\_volume\_without\_vault\_key | Block volumes in a security zone must use a customer-managed master encryption key in the Vault service. They can't use the default encryption key managed by Oracle.          |
| 4.2.2              | 2         | deny boot\_volume\_without\_vault\_key  | Boot volumes in a security zone must use a customer-managed master encryption key in the Vault service. They can't use the default encryption key managed by Oracle.           |
| 4.1.2              | 2         | deny buckets\_without\_vault\_key       | Object Storage buckets in a security zone must use a customer-managed master encryption key in the Vault service. They can't use the default encryption key managed by Oracle. |
| 4.3.1              | 2         | deny file\_system\_without\_vault\_key  | File systems in the security zone must use a customer-managed master encryption key in the Vault service. They can't use the default encryption key managed by Oracle.         |

## <a name="2-4-0-sch-update">Service Connector Hub Improved Configuration</a>
The [Service Connector Hub module](./config/mon_service_connector.tf) as announced in [Updated Logging Architecture](#2-3-6-updated-logging) has been updated to optionally deploy Service Connector Hub related resources. As a result, existing users need to set *enable_service_connector* and *activate_service_connector* variables to *true* for Service Connector Hub resources to be created and to activate the service. For details, look at *enable_service_connector* and *activate_service_connector* variables in [VARIABLES.md](./VARIABLES.md#logging_variables).

When deploying an Object Storage bucket as Service Connector target, users can now bring an existing key for bucket encryption. For details, look at *existing_service_connector_bucket_vault_compartment_id*, *existing_service_connector_bucket_vault_id* and *existing_service_connector_bucket_key_id* variables in [VARIABLES.md](./VARIABLES.md#logging_variables). Aligning with the [CIS Profile Levels](#2-4-0-cis-level) feature, if *cis_level* is set to 1, the bucket is encrypted with an Oracle-managed key; if *cis_level* is set to 2, a customer-managed key (either provided or managed by Landing Zone) is used for bucket encryption.

## <a name="2-4-0-vss-update">Vulnerability Scanning Improved Configuration</a>
Users have more control on Landing Zone Vulnerability Scanning recipes. It is now possible to specify the levels for port scan, agent-based scan and CIS setting for agent-based scans. Additionally, users can enable file scanning for Linux systems and specify the folders to scan. Variables are described in [VARIABLES.md](./VARIABLES.md#vss_variables).

Vulnerability Scanning is now disabled by default in CIS Landing Zone. Moving forward, the intent is enabling by default only those services that are required by CIS Benchmark. Existing users who are managing Vulnerability Scanning resources with Landing Zone should simply enable it back, by setting *vss_create* variable to true.

A bug preventing Vulnerability Scanning target creation in default enclosing compartment has been fixed.

## <a name="2-4-0-appdev-bucket-update">Application Bucket Improved Configuration</a>
Previous to this release, CIS Landing Zone would manage a sample bucket in the Application compartment (a.k.a AppDev) and encrypt it with a customer-managed key. This has changed. Now the bucket creation is optional, and when deployed, the user has a choice to bring an existing key for encryption. Aligning with the [CIS Profile Levels](#2-4-0-cis-level) feature, if *cis_level* is set to 1, the bucket is encrypted with an Oracle-managed key; if *cis_level* is set to 2, a customer-managed key (either provided or managed by Landing Zone) is used for bucket encryption.

## <a name="2-4-0-datasafe-perms">Data Safe Permissions</a>
In the config directory, management permission for the Data Safe family has been added to the Database Administrators and Exadata Infrastructure Administrators groups. Read permission for the Data Safe family has been added to the Auditors group.

In the pre-config directory, read permission for the Data Safe family has been added to the Database Administrators and Auditors groups.

##

# July 11, 2022 Release Notes - 2.3.6
1. [Cloud Guard Events](#2-3-6-cg-events)
1. [Updated Logging Architecture](#2-3-6-updated-logging)
1. [Terraform OCI Provider Moved to oracle/oci](#2-3-6-provider-switch)
1. [Architecture Center Tag](#2-3-6-arch-center-tag)
1. [CIS Compliance Checking Script Update](#2-3-6-cis-script-update)

## <a name="2-3-6-cg-events">Cloud Guard Events</a>
Cloud Guard events have been added to Landing Zone notifications framework. Now users can be notified about Cloud Guard problems that exceeds a user provided criticality threshold.  To support this two new variables have been added to the Cloud Guard Section: `cloud_guard_risk_level_threshold` and `cloud_guard_admin_email_endpoints`. The risk_level_threshold determines what problems will trigger the event rule and send an email to the subscription in the new topic. A level of 'High' will include any problems with a risk level of High or above. This would include High and Critical problems. The event rule looks at any of the 3 Cloud Guard events: Problem Detected, Problem Dismissed and Problem Remediated.

## <a name="2-3-6-updated-logging">Updated Logging Architecture</a>
The [Service Connector Hub module](./config/mon_service_connector.tf) has been updated to align with the [best practice architecture for third-party SIEM tools](https://github.com/oracle-quickstart/oci-arch-logging-splunk).
Now there is a single Landing Zone Service Connector that ingests three log sources (Audit logs, VCN flow logs and Object Storage logs) into a target resource of choice: Object Storage Bucket, Stream or Function.
Landing Zone creates the Bucket and can either create the Stream or use an existing one. If a Function is the target, it must be provided as an input.

## <a name="2-3-6-provider-switch">Terraform OCI Provider Moved to oracle/oci</a>
Landing Zone has been updated with the new home for Terraform OCI provider. It has moved to oracle/oci from hashicorp/oci. 
- Existing Landing Zone customers who use Terraform CLI are required to replace the provider in the state file. To update the state file, run the command below in the folder where the state file is present:

        > terraform state replace-provider hashicorp/oci oracle/oci

- Existing Landing Zone customers who use OCI Resource Manager do not need to do anything, as Resource Manager will update the state file based on the new Landing Zone configuration. 

As part of this move, we have introduced provider requirements expressed in [provider.tf](./config/provider.tf):
- Terraform required version >= 1.0.0
- OCI provider version >= 4.78.0

## <a name="2-3-6-arch-center-tag">Architecture Center Tag</a>
A [defined tag](./config/mon_tags.tf) to track Landing Zone deployments through [OCI Architecture Center](https://docs.oracle.com/solutions/) has been added.

## <a name="2-3-6-cis-script-update">CIS Compliance Checking Script Update</a>
The CIS Compliance checking script now consolidates regional output.  There is a single directory which contains the summary report and findings reports in a directory, the name includes the tenancy name and datetime ex. `<tenancy-name>-2022-MM-DD_HH-MM/`.  The findings CSV in that directory now have a region column to tell you which region the resource is located. 

In addition two new flags have been added:
- `--region` - pass an OCI region name(s) ex. `--region us-ashburn-1,eu-frankfurt-1` and the script will check that region's resources for CIS compliance 
- `--raw` - will output all OCI resource data collected into CSV files with the OCI Service name 

For more details on these flags [compliance-script.md](./compliance-script.md)

# June 13, 2022 Release Notes - Stable 2.3.5
1. [CIS Compliance Checking Script 1.2 update](#2-3-5-script-update)
1. [CIS 1.2 OCI IAM Policy Updates and Storage Admin](#2-3-5-storage_admin)
1. [Connectivity Section Usability Improvements in Resource Manager](#2-3-5-conn_usage)
1. [Removed Public RDP Access](#2-3-5-rdp-public-removal)


## <a name="2-3-5-script-update">CIS Compliance Checking Script 1.2 update</a>
The CIS reports script ([cis_reports.py](./scripts/cis_reports.py)) has been updated to check a tenancy’s compliance with the [CIS OCI Foundations Benchmark 1.2.0]( https://www.cisecurity.org/benchmark/oracle_cloud).  In addition to the new compliance checks, we have streamlined the checks in non-home regions to exclude the IAM since it is redundant.  We also added a new flag `--level` which allows you to run all the CIS OCI Foundations Benchmark 1.2 checks or only those checks associated with Level 1.  The [documentation](./compliance-script.md) for the CIS reports script has been updated to reflect this release.

You can learn about what was added to version 1.2 of the benchmark [here](https://www.ateam-oracle.com/post/the-center-for-internet-security-oracle-cloud-infrastructure-foundations-benchmark-12-release-update). 


## <a name="2-3-5-storage_admin">CIS 1.2 OCI IAM Policy Updates and Storage Admin</a>
We have introduced a group for storage management, entitled to delete OCI storage resources across Landing Zone compartments. The feature implements the recommendation 1.14 of CIS OCI Foundations Benchmark v1.2.0 that states *Ensure storage service-level admins cannot delete resources they manage*, ensuring segregation of duties from service-level administrators, who cannot delete resources they are managing.

Our recommendation for using this group is to place users in it when they must delete an OCI storage resource and then remove their access once that resource is deleted.

In addition we reviewed our policy for consistency.

## <a name="2-3-5-conn_usage">Connectivity Section Usability Improvements</a>
The *Connectivity* variables group in [schema.yml](./config/schema.yml) for OCI Resource Manager UI have been split for improved usability. Now we have separate sections for Hub/Spoke, Public Connectivity, Connectivity to on-premises and DRG. Some section titles and variables descriptions have also been updated.

## <a name="2-3-5-rdp-public-removal">Removed Public RDP Access</a>
We no longer grant RDP access to the bastion NSGs for `public_src_bastion_cidrs` CIDR addresses thus preventing public access to RDP.

# May 11, 2022 Release Notes - Stable 2.3.4
1. [Configurable Cloud Guard Alerting](#cg_alerting)
1. [Advanced Options Check Preservation in Resource Manager](#orm_adv_options)
1. [Notification Endpoints not Required by CIS Not Shown By Default](#hidden_endpoints)
1. [ExaCS VCN Route Table Fix](#exacs_vcn_rt_fix)

## <a name="cg_alerting">Configurable Cloud Guard Alerting based on Problem Risk Level</a>
Cloud Guard Alerting can optionally be configured by the Landing Zone. Two new variables have been added to the Cloud Guard Section: cloud_guard_risk_level_threshold and cloud_guard_admin_email_endpoints. A new topic and new Event rule will be created only if a valid Email Endpoint is provided. The risk_level_threshold determines what problems will trigger the event rule and send an email to the subscription in the new topic. A level of 'High' will include any problems with a risk level of High or above. This would include High and Critical problems. The event rule looks at any of the 3 Cloud Guard events: Problem Detected, Problem Dismissed and Problem Remediated.

## <a name="orm_adv_options">Advanced Options Check Preservation for Resource Manager</a>
CIS Landing Zone interface for Resource Manager has check boxes allowing for advanced input options, hiding or showing groups of variables. The state of these options used to be reset when users needed to update the variables in the UI, hiding options chosen previously. Now the state is saved and no longer reset. Changes made in [config/variables.tf](./config/variables.tf).

## <a name="hidden_endpoints">Notification Endpoints not Required by CIS Not Displayed By Default</a>
Except for Security and Network notifications, all other endpoints are no longer displayed by default in [config/schema.yml](./config/schema.yml) for OCI Resource Manager. A new _Additional Notification Endpoints_ check box displays them when checked. 

## <a name="exacs_vcn_rt_fix">ExaCS VCN Route Table Fix</a>
A fix in the [route table of the Client subnet](./config/net_exacs_vcns.tf) allows for proper on-premises routing with or without a DMZ VCN. If a DMZ VCN is deployed, traffic to an on-premises IP address goes through the VCN. Otherwise, traffic goes to on-premises directly through the DRG.

# April 6, 2022 Release Notes - Stable 2.3.3
1. [Cloud Guard Updates](#cg_updates)
1. [VSS Policy Update](#vss_update)
1. [Code Examples Aligned with Deployment Guide](#code_examples)

## <a name="cg_updates">Cloud Guard Updates</a>
- [Cloud Guard policy](./config/iam_service_policies.tf) has been simplified with *Allow service cloudguard to read all-resources in tenancy*. This way no policy changes are needed as new services are integrated with Cloud Guard.
- [Cloud Guard enablement](./config/mon_cloud_guard.tf) and [target creation logic](./modules/monitoring/cloud-guard/main.tf) have been updated, but still based on *cloud_guard_configuration_status* variable. When the variable is set to 'ENABLE', Cloud Guard is enabled and a target is created for the Root compartment. **Customers need to make sure there is no pre-existing Cloud Guard target for the Root compartment or target creation will fail**. If there is a **pre-existing** Cloud Guard target for the Root compartment, set the variable to 'DISABLE'. In this case, any **pre-existing** Cloud Guard Root target is left intact. However, keep in mind that once you set the variable to 'ENABLE', Cloud Guard Root target becomes managed by Landing Zone. If later on you switch to 'DISABLE', Cloud Guard remains enabled but the Root target is deleted.

## <a name="vss_update">VSS Policy Update</a>
[Policy update](./config/iam_service_policies.tf) allowing Vulnerability Scanning Service (VSS) to scan containers in OCI Registry: *Allow service vulnerability-scanning-service to read repos in tenancy*.

## <a name="code_examples">Code Examples Aligned with Deployment Guide</a>
An [examples](./examples/) folder has been added showcasing input variables for the various deployment samples provided in the [deployment guide](DEPLOYMENT-GUIDE.md). The examples follow Oracle documentation guidelines for acceptable company name.

# March 18, 2022 Release Notes - Stable 2.3.2
1. [Deployment Guide](#deployment_guide)
1. [Reviewed IAM Admin Policies](#iam_policies_review)

## <a name="deployment_guide">Deployment Guide</a>
A compreehensive [deployment guide](DEPLOYMENT-GUIDE.md) for CIS Landing Zone is now available. It covers key deployment considerations, the architecture, major deployment scenarios, customization guidance, detailed steps how to deploy using Terraform CLI and with Resource Manager UI/CLI as well as various deployment configuration samples.

## <a name="iam_policies_review">Reviewed IAM Admin Policies</a>
IAM admin policy has been updated to not allow IAM administrators to manage compartments and policies at the Root compartment, thus avoiding privilege escalation.

# February 25, 2022 Release Notes - Stable 2.3.1
1. [Configurable Spoke Subnet Names and Subnet Sizes](#spoke_config)
1. [Updated Compute Dynamic Group to support OS Management](#dg_osms)
1. [Fixed Internet Gateway Creation in ExaCS VCN](#exacs_fix)
1. [Updated Bastion NSG to include RDP](#rdp_update)
1. [Tagging Support](#tagging)

## <a name="spoke_config">Configurable Spoke Subnet Names and Subnet Sizes</a>
The names and the size of subnets created in spoke VCN(s) can now be configured using the variables: **subnets_names** and **subnets_sizes**. Ex. `["front", "middle", "back"]` and `["12","8","10"]`.  Additional customization of spoke VCNs can be done in net_vcn.tf or with  using [Terraform Override Files](https://www.terraform.io/language/files/override).
Check [Known Issues](README.md#know-issues) section for an issue affecting custom subnets sizes in Resource Manager UI.

## <a name="dg_osms">Updated Compute Dynamic Group to support OS Management</a>
Added IAM policy statements to the compute agent dynamic group policy to include support for OS Management.

## <a name="exacs_fix">Fixed Internet Gateway Creation in ExaCS VCN</a>
Disabled creation of Internet Gateway in ExaCS VCNs.

## <a name="rdp_update">Updated Bastion NSG to include RDP</a>
Added port 3389 to the Bastion Network Security Group (NSG) to support Remote Desktop Protocol (RDP) for Windows based instances.

## <a name="tagging">Tagging Support</a>
The Landing Zone fully supports definition and usage of defined_tags and freeform_tags for all resources. In this release there is no additional variable to be set in the quickstart-input.tfvars. Tag definition and usage can be set using [Terraform Override Files](https://www.terraform.io/language/files/override).

Usage Overview:
- Defined tags - At the moment, using Defined Tags is a two step process.
  1. Create the defined tags.
  1. Use the defined tags.
- Freeform tags - Freeform tags can be used at any time. You simply assign a map of freeform tags, to a predefined local variable in an override file, for example ```all_keys_freeform_tags = {"cis-landing-zone" : "${var.service_label}-quickstart"}```.

Please note that space characters (' ') in the tag names are not supported by OCI.

# February 02, 2022 Release Notes - Stable 2.3.0
1. [Cross Region Landing Zone](#cross_region_lz_2_3_0)
1. [Bring Existing Dynamic Groups](#byodg_2_3_0)
1. [CCCS Guard Rails](#script_2_3_0)
1. [Landing Zone Logo](#lz_logo_2_3_0)
1. [Customized VCN and Subnet deployment option](#lz_vcn_2_3_0)

## <a name="cross_region_lz_2_3_0">Cross Region Landing Zone</a>
When you run Landing Zone's Terraform, some resources are created in the home region, while others are created in a region of choice. Among home region resources are compartments, groups, dynamic groups, policies, tag defaults and an infrastructure for IAM related notifications (including events, topics and subscriptions). Among resources created in the region of choice are VCNs, Log Groups, and those pertaining to security services like Vault Service, Vulnerability Scanning, Service Connector Hub, Bastion. The home region resources are automatically made available by OCI in all subscribed regions.

Some customers want to extend their Landing Zone to more than one region of choice, while reusing the home region resources. One typical use case is setting up a second region of choice for disaster recovery, reusing the same home region Landing Zone resources. A more broad use case is implementing a single global Landing Zone across all subscribed regions. These use cases are now supported via the newly introduced *extend_landing_zone_to_new_region*. When set to true, compartments, groups, dynamic groups, policies and resources pertaining to home region are not provisioned, but reused instead.

## <a name="byodg_2_3_0">Bring Existing Dynamic Groups</a>
As with groups, Landing Zone now supports reusing existing *dynamic* groups. These dynamic groups are thought to be used by OCI Functions, Compute's management agent and databases for calling out other services. 

## <a name="script_2_3_0">CCCS Guard Rails</a>
The Compliance Checking script's summary report now includes a column for CCCS Guard Rails.

## <a name="lz_logo_2_3_0">Landing Zone Logo</a>
Landing Zone has been gifted with a logo. A courtesy from our colleague [Chris Johnson](https://github.com/therealcmj).   

## <a name="lz_vcn_2_3_0">Customized VCN and Subnet deployment option</a>
This release provides the option to easily customize your VCNs and Subnets in terms of cidr ranges and naming using a map resource called custom_vcns_map.
Please note as part of this release we have also updated the default Database subnet to include a routing rule for sending traffic destined for 0.0.0.0/0 to the NAT Gateway.
However the default Network Security Group will still prevent any egress to the internet until it is changed by you.


# December 02, 2021 Release Notes - Stable 2.2.0
1. [Updated Topics and Subscription Module (Impacts existing deployments)](#topics_2_2_0)
1. [Enablement of Operational Events and Alarms Specific to Compute, Storage, Database and Governance](#events_and_alarms_2_2_0)
1. [Compliance Checking Script Runs in All Regions](#script_update_2_2_0)
1. [Click to Deploy button](#click_to_deploy_2_2_0)
1. [Added SVG versions of Core Architecture Files](#svg_architecture_files)
1. [Added an optional Budget and Budget Alert Rule](#budget_2_2_0)


## <a name="topics_2_2_0">Updated Topics and Subscription Module (Impacts existing deployments)</a>
In previous versions of the Landing Zone Topics and Subscriptions were a single module.  Going forward there will be a [Topics Module](modules/topics-v2/toopics/README.md) and a [Subscription Module](modules/topics-v2/subscriptions/README.md). **Due to this change upgrading an existing Landing Zone deployment will cause the Security Topic and Subscriptions as well as the Network Topic and Subscriptions to be deleted and recreated.** This will require users receiving these email notifications to re-accept their subscriptions.

## <a name="events_and_alarms_2_2_0">Enablement of Operational Events and Alarms Specific to Compute, Storage, Database and Governance</a>
Customers can now deploy events and alarms specific to operational areas including Compute, Storage, Database and Governance as part of the default Landing Zone deployment. Operational alarms and events can be enabled by entering an email address in. This includes following alarms:
- AppDev Compartment
    - Instance based monitoring and alerting of high cpu and high memory usage for instances deployed in the AppDev compartment.
    - Bare metal unhealthy and VM maintenance alarms are also part of the new core compute alarm set.
- Database Compartment 
    - Databases deployed in the Database compartment operational events and alerts have been enabled for for high ADB CPU and high ADB Storage usage.
    - Autonomous Database Critical Events and ExaData CS Infrastructure events are now tracked in this release.
- Network Compartment
    - Up/Down status for VPN and FastConnect services in the Network compartment of the Landing Zone.

## <a name="script_update_2_2_0">Compliance Checking Script Runs in All Regions</a>
The compliance checking script now runs checks on all available regions in the tenancy and has improved handling of Oracle PSM policy statements.

## <a name="click_to_deploy_2_2_0">Click to Deploy button</a>
Resource Manager stack can be created directly from GitHub repository through a single button click. The zip file with the source code is passed directly to Resource Manager Create Stack API. 

## <a name="svg_architecture_files">Added SVG versions of Core Architecture Files</a>
Added SVG versions of Core Architecture Files so users can modify the architectures using Draw.io.

## <a name="budget_2_2_0">Added an optional Budget and Budget Alert Rule</a>
Customers can now choose to deploy a budget at the root or enclosing compartment level to track monthly spending and be alerted if a forcasted spending breaches a defined threshold. 

A Cost Managment Admin group is also created that grants permission to Create,Update,Delete budgets and also review Cost Data in the UI or by downloading the detailed Cost Reports.
Cost Data View Only permissions have been added to the policies for: Auditor, Database Admin, AppDev Admin, Network Admin and Security Admin allowing members of these groups to review spending. 
  
# October 13, 2021 Release Notes - Stable 2.1.1
1. [CIS Compliance Checking Script Updates](#cis_script_2_1_1)
1. [Bastion Service Enabled by public_src_bastion_cidrs](#bastion_service_update)

## <a name="cis_script_2_1_1">CIS Compliance Checking Script Updates</a>
CIS Compliance checking script will now prepend the OCI tenancy's display name to the output directory it creates if no directory is specified.  An example output directory `tenancy_display_name-20211013`.

## <a name="bastion_service_update">Bastion Service Enabled by public_src_bastion_cidrs</a>
Now [OCI Bastion service] (https://docs.oracle.com/en-us/iaas/Content/Bastion/Concepts/bastionoverview.htm) is enabled when one or more *public_src_bastion_cidrs* are provided **and** a single VCN deployment is selected.  In the previous version it was enabled by default in a single VCN deployment.

# September 24, 2021 Release Notes - Stable 2.1.0
1. [Ability to Provision Infrastructure for Exadata Cloud Service Deployments](#exadata_2_1_0)
1. [OCI Bastion Service Integration](#bastion_2_1_0)
1. [Individual Security Lists for Subnets](#sec_lists_2_1_0)
1. [Ability to Rename Compartments](#cmp_renaming_2_1_0)
1. [Updates to NSGs and Route Rules Descriptions](#rules_descriptions_update_2_1_0)
1. [Input Variable for SSH Connectivity from On-premises Network](#on_prem_ssh_cidrs_2_1_0)
1. [Updates to Resource Manager Interface](#orm_update_2_1_0)

## <a name="exadata_2_1_0">Ability to Provision Infrastructure for Exadata Cloud Service Deployments</a>
Landing Zone can now provision VCNs, compartment, group and policies for Exadata Cloud Service (ExaCS) deployments. The provisioned resources are deployed in tandem with the overall Landing Zone configuration. VCNs are provisioned with client and backup subnets. If a Hub & Spoke network architecture is being deployed, the ExaCS VCNs are configured as spoke VCNs. A compartment is by default created for the ExaCS infrastructure and an extra group and policies are configured accordingly. Optionally, users may opt for deploying ExaCS infrastructure in the database compartment with appropriate permissions granted to database administrators.

## <a name="bastion_2_1_0">OCI Bastion Service Integration</a>
Customers can now leverage OCI Bastion Service in Landing Zone. A Bastion resource is provisioned into a VCN if a single VCN or a single ExaCS VCN is being deployed. Customers can later on create a Bastion session using the provisioned Bastion resource. The Bastion resource is not provisioned for Hub & Spoke architecture or if the Landing Zone VCNs are connected to an on-premises network. In these cases, SSH inbound access is expected to be provided by Bastion servers in the DMZ (Hub) or hosts in the on-premises network.

## <a name="sec_lists_2_1_0">Individual Security Lists for Subnets</a>
Individual security lists are now created for all subnets. This is useful for customers planning on deploying services that require Security Lists instead of Network Security Groups.

## <a name="cmp_renaming_2_1_0">Ability to Rename Compartments</a>
Landing Zone creates compartments with auto-generated names, prefixed by the service_label variable value. Landing Zone compartments can be renamed at any point in time with all policies adjusted accordingly. 

## <a name="rules_descriptions_update_2_1_0">Updates to NSGs and Route Rules Descriptions</a>
The descriptions of rules in NSGs and route tables have been updated aiming at more clarity and verbiage standardization.

## <a name="on_prem_ssh_cidrs_2_1_0">Input Variable for SSH Connectivity from On-premises Network</a>
Variable *onprem_src_ssh_cidrs* is introduced. It is a list of on-premises CIDR blocks allowed to connect to Landing Zone over SSH. It is added to network security rules for ingress connectivity to Landing Zone networks. The *on_prem_ssh_cidrs* must be a subset of the *onprem_cidrs* variable, which are used for routing between on-premises and Landing Zone networks.

## <a name="orm_update_2_1_0">Updates to Resource Manager Interface</a>
With the introduction of Exadata Cloud Service support, Landing Zone schema.yaml has been updated for better usability in OCI Resource Manager. A new variable group named 'Connectivity' has been introduced, containing variables for defining properties that control the sources and destinations for Landing Zone connectivity. 


# August 12, 2021 Release Notes - Stable 2.0.3
1. [Ability to use existing Dynamic Routing Gateway (DRG) v2 with the Landing Zone](#existing_drg_2_0_3)
1. [Consolidated Network and IAM Notifications](#notifications_consolidation_2_0_3)
1. [Database Customer Managed Key Support](#database_key_support_2_0_3)
1. [Compliance Checking supports free tier tenancy](#cis_report_update_2_0_3)


## <a name="existing_drg_2_0_3"></a>1. Ability to use existing Dynamic Routing Gateway (DRG) with the Landing Zone
Customers that have an existing DRG v2 (a DRG created after April 15, 2021) can now use that existing DRG v2 instead of having the Landing Zone create a new DRG v2. This is useful for customers that have connected a FastConnect to an existing DRG.

## <a name="notifications_consolidation_2_0_3"></a>2. Consolidated Network and IAM Notifications
In previous versions of the Landing Zone notification event rules were created for each CIS benchmark monitoring recommendation.  To help reduce the number of event rules created all the IAM recommendations are combined into a single event rule and all the network recommendations are combined into another event rule. 

## <a name="database_key_support_2_0_3"></a>3. Autonomous Database Customer Managed Key Support
Database Administrators now have the ability to use keys from OCI Vaults in the security compartment to encrypt databases in the database compartment.

## <a name="cis_report_update_2_0_3"></a>4. Compliance Checking supports free tier tenancy
Compliance Checking script can now be run free tier OCI tenancy.

# July 2021 Release Notes - Stable 2.0.0
1. [Ability to provision the Landing Zone with narrower permissions](#narrower_permissions)
1. [Ability to provision Landing Zone within an enclosing compartment at any level in the compartment hierarchy](#enclosing_compartment)
1. [Ability to reuse existing groups when provisioning the Landing Zone](#existing_groups)
1. [Hub and Spoke Network Architecture plus networking enhancements](#hub_spoke_network)


## <a name="narrower_permissions"></a>1. Ability to provision the Landing Zone with narrower permissions
Before this release, the Landing Zone required a user with wide permissions in the tenancy in order to be provisioned. Typically, but not necessarily, this user was a member of the *Administrators* group. That has changed. Now the Landing Zone can be provisioned by a user with narrower permissions. However, some pre-requisites need to be satisfied. Specifically, the Landing Zone requires policies created at the tenancy level and broad permissions at the compartment where it is going to be provisioned. 

The Landing Zone handles these requirements with a new Terraform root module that's expected to be executed by a user with wide permissions (typically a member of the *Administrators* group). The module is available in the *pre-config* folder and provisions the following:
	
1. An enclosing compartment for the Landing Zone compartments. 
2. Optionally, a group with the required permissions to provision the Landing Zone in the enclosing compartment.
3. Optionally, Landing Zone required groups for segregation of duties. These groups can then simply be reused when provisioning the Landing Zone.
4. Optionally, required permissions at the tenancy level granted to Landing Zone groups, like permissions granted to Security and IAM administrators.

The variables controlling the pre-config module behavior are described in [Pre-Config Module Variables section](VARIABLES.md#pre_config_input_variables).
	
## <a name="enclosing_compartment"></a>2. Ability to provision Landing Zone within an enclosing compartment at any level in the compartment hierarchy
This can be done by a *wide-permissioned* user or a *narrower-permissioned* user. If done by the *wide-permissioned* user, the steps described in the previous section MUST be skipped. If done by a *narrower-permissioned* user, the steps in the previous section are required. **A _narrower-permissioned_ user is only allowed to provision the Landing Zone in a enclosing compartment previously designated by a _wide-permissioned_ user.**
	
The existing Landing Zone config module has been extended to support this use case. The module keeps backwards compatibility, i.e., the new variables default values keeps the module current behavior unchanged. In other words, if you execute the config module as-is, the four Landing Zone compartments are created directly under the root compartment with all policies created at the root compartment. 

The module behavior is controlled by variables described in the [Enclosing Compartment Variables section](VARIABLES.md#enc_cmp_variables).
	
## <a name="existing_groups"></a>3. Ability to reuse existing groups when provisioning the Landing Zone
Previously, every Landing Zone execution would create groups. However, it's acknowledged that a customer may want to create multiple Landing Zones but only one set of groups, reusing them across the Landing Zones. 

The module behavior is controlled by variables described in the [Existing Groups Reuse Variables section](VARIABLES.md#existing_groups_variables).

## <a name="hub_spoke_network"></a>4. Hub and Spoke Network Architecture plus networking enhancements

Before this release, the Landing Zone would deploy a single VCN with three subnets designed for a 3-tier application with DRG if on-premises connectivity was required.  In this new release we enhanced the networking and network security modules to can support the creation of multiple VCNs (spokes or stand-alone) and the following Hub and Spoke network architectures:
- **Access to multiple VCNs in the same region:** This scenario enables communication between an on-premises network and multiple VCNs in the same region over a single FastConnect private virtual circuit or Site-to-Site VPN and uses a DRG as the hub.
- **Access between multiple networks through a single DRG with a firewall between networks:** This scenario connects several VCNs to a single DRG, with all routing configured to send packets through a firewall in a hub VCN before they can be sent to another network.

In addition to the above architectures, you can choose if want to allow the creation of Internet Gateways and NAT Gateways to provide a more isolated network. Lastly, we have also added support for various network variables to take lists of CIDR ranges instead of a single CIDR. 

The module behavior is controlled by variables described in the [Networking Variables section](VARIABLES.md#networking-variables).


# June 2021 Release Notes - Stable 1.1.1
1. [Logging Consolidation with Service Connector Hub](#logging_consolidation)
1. [Vulnerability Scanning](#vulnerability_scanning)

	
## <a name="logging_consolidations"></a>1. Logging Consolidation with Service Connector Hub
The Landing Zone enables/collects logs for a few services, like VCN and Audit services. From a governance perspective, it's interesting that these logs get consolidated and made available to security management tools. This capability is now availabe in the Landing Zone with the Service Connector Hub, that reads logs from different sources and sends them to a target that the user chooses. By default, this target is a bucket in the Object Storage service, but functions and streams can also be configured as targets. As the usage of a bucket, function or stream may incur in costs to our customers, Landing Zone users must explicitly activate Service Connector Hub by setting variables in the Terraform configuration, as described in [Logging Variables](terraform.md#logging_variables) section.

To delete or change a Service Connector that has an Object Storage bucket as a target, you must manually remove the target from the Service Connector and manually delete the bucket. A bucket with objects cannot be deleted via Terraform.

## <a name="vulnerability_scanning"></a>2. Vulnerability Scanning
The Landing Zone now enables scanning through the Vulnerability Scanning Service (VSS), creating a scan recipe and scan targets by default. The recipe is set to run every week on sundays and the targets are set to all four Landing Zone compartments. Running the Landing Zone as is, weekly scans are automatically executed for any instances deployed in any of the Landing Zone compartments. The scan results are made available in the Security compartment and can be verified in the OCI Console. 

Scanning can be disabled in the Landing Zone, and the scan frequency and targets can be changed as well. Disabling scanning and changing the frequency are controlled by setting variables in the Terraform configuration, as described in [Scanning Variables](terraform.md#vss_variables) section, while targets can be changed in the vss.tf file. The Vulnerability Scanning Service is free.
