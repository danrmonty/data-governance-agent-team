"""Industry sentences for recognized terms. In-force notes own the operating bullets."""

# facet, then "term || sentence" lines. A term with no "||" is a facet name.

CURRICULUM = """
operating-model
Centralized governance || Centralized governance keeps decision rights in one body. Naming the pattern does not switch this organization's operating model.
Federated governance || Federated governance leaves domain decisions with domain owners under a shared policy. Naming the pattern does not switch this organization's operating model.
Hybrid governance || Hybrid governance mixes a central policy set with domain decisions. Naming the pattern does not switch this organization's operating model.

reference-data
Data quality dimensions (accuracy, completeness, consistency, timeliness, validity, uniqueness) || These six names are the usual axes of a quality rule. Listing them does not create a rule and does not set a score.
Master data || Master data is the shared record of a core entity, such as a customer or a product. Building or blessing that record belongs to the data-engineering peer.
Reference data || Reference data is a shared code set, such as a country or a status. This team may cite it. It does not publish the code set as a warehouse table.
Golden record || A golden record is the chosen surviving row for one entity. Survivorship and the table that holds it belong to the data-engineering peer.
Survivorship rules || Survivorship rules say which source wins when master-data values disagree. Writing them into a pipeline is out of scope here.

metadata
Metadata || Metadata is data about data. Business, technical, and operational metadata are three kinds. A metadata product is not the artifact store.
Business metadata || Business metadata is the meaning a person needs, such as a definition or an owner. The glossary and the metric definition hold that meaning when they are approved.
Technical metadata || Technical metadata describes structure, such as a column or a schema. The data-engineering peer publishes it. This team may cite an id.
Operational metadata || Operational metadata describes a run, such as a timestamp or a row count. A freshness stamp from the data-engineering peer is operational metadata. This team does not write one.
Data catalog || A data catalog is a product that indexes assets. Naming one does not install it. The artifact store holds governance artifacts whether or not a catalog product exists.
Data dictionary || A data dictionary lists fields and their technical meaning. It is not the business glossary, and a dictionary row is not an approved metric definition.
Lineage || Lineage is the record of where a data set came from and what it feeds. The data-engineering peer writes pipeline lineage. This team may cite a lineage id as evidence.
Impact analysis || Impact analysis lists what would change if a definition, a column, or a policy changed. The analysis is an input to a draft. It is not the approval.
Active metadata || Active metadata is metadata that a tool updates from running systems. A vendor feature by that name is not required, and an automatic update is not an approval.

metric-products
Semantic layer || A semantic layer is a product that exposes metrics and dimensions to consumers. The product is a parameter. The metric definition in the artifact store is the governed text.
Metric store || A metric store is a product that holds metric logic. This organization does not treat that product as the decision log or as the artifact store. A product name does not install one.

privacy-instruments
Data subject rights || Data subject rights are the legal claims a person can make about personal data, such as access or deletion. This team may draft the local process. It does not fulfill the request.
GDPR || The General Data Protection Regulation is a European Union law. Naming it does not adopt it as this organization's regulatory scope.
CCPA / CPRA || The California Consumer Privacy Act and the California Privacy Rights Act are California laws. Naming them does not adopt them as this organization's regulatory scope.
Data processing agreement || A data processing agreement is a contract between a controller and a processor. Drafting support may describe one. Legal counsel approves the agreement. This team does not sign it.

maturity
Governance maturity model || A governance maturity model scores how developed a program is. The score does not publish an artifact, certify a metric, or close a gap.
Data quality maturity || Data quality maturity is a score of quality practice. The score does not change a quality rule and does not certify a metric.
"""
