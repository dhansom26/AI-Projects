# BRD: Digital Loan Origination Platform

## Business context
A retail bank wants to digitize personal-loan origination across web and mobile channels. The platform must support application capture, identity verification, document upload, credit assessment integration, approval workflow, and status notifications.

## Functional requirements
- FR-01: Customers can start, save, and resume a loan application.
- FR-02: Customers can upload identity, income, and address documents.
- FR-03: The platform integrates with an external credit bureau.
- FR-04: Applications route to automated or manual underwriting based on configurable rules.
- FR-05: Customers can view application status and receive notifications.
- FR-06: Operations users can search applications and review audit history.

## Non-functional requirements
- NFR-01: Target 99.9% monthly availability.
- NFR-02: Support 1,000 concurrent users initially, with a growth path to 5,000.
- NFR-03: Encrypt sensitive data in transit and at rest.
- NFR-04: Record auditable access to customer and application data.
- NFR-05: Standard customer-facing API response target is under 2 seconds at the 95th percentile, excluding external bureau latency.

## Constraints and assumptions
- Existing bank identity and customer systems remain authoritative.
- Credit bureau availability is outside the bank's direct control.
- Regulatory, retention, and consent requirements must be confirmed with the bank's compliance team.