"""Industry sentences for recognized terms. In-force notes own the operating bullets."""

# facet, then "term || sentence" lines. A term with no "||" is a facet name.

CURRICULUM = """
operating-model
Centralized governance || Centralized governance keeps decision rights in one body. Naming the pattern does not switch this organization's operating model.
Federated governance || Federated governance leaves domain decisions with domain owners under a shared policy. Naming the pattern does not switch this organization's operating model.
Hybrid governance || Hybrid governance mixes a central policy set with domain decisions. Naming the pattern does not switch this organization's operating model.

quality-dimensions
Data quality dimensions (accuracy, completeness, consistency, timeliness, validity, uniqueness) || These are six measurable characteristics of data, not a code set and not reference data. Accuracy is the degree to which data matches reality. Completeness is the degree to which required records and values are present. Consistency is the degree to which values for the same entity do not contradict each other. Timeliness is the degree to which data reflects the period it represents and is fresh enough for the use. Validity is the degree to which data is in the expected range and format. Uniqueness is the degree to which each entity is represented once. Naming an axis does not create a quality rule and does not set a score.

reference-data
Master data || Master data is the shared data about a core entity, such as a customer or a product. The definition of that entity is a glossary or standard concern for this team. Building or blessing the table belongs to the data-engineering peer.
Reference data || Reference data is a shared code set, such as a country or a status. This team may cite it. It does not publish the code set as a warehouse table.
Golden record || A golden record is the trusted representation of one entity. It may combine attributes from more than one source. It is not always one surviving source row. The survivorship standard, when adopted, is a standard in this program. The table that stores the record belongs to the data-engineering peer.
Survivorship rules || Survivorship rules say which source wins for each attribute when master-data values disagree. Adopted as a standard, they are a program-owner promise. Writing them into a pipeline belongs to the data-engineering peer.

metadata
Metadata || Metadata is data about data. Business, technical, and operational metadata are three kinds. A metadata product is not the artifact store.
Business metadata || Business metadata is the meaning a person needs, such as a definition or an owner. The glossary and the metric definition hold that meaning when they are approved.
Technical metadata || Technical metadata describes structure, such as a column or a schema. The data-engineering peer publishes it. This team may cite an id.
Operational metadata || Operational metadata describes a run, such as a timestamp or a row count. A freshness stamp from the data-engineering peer is operational metadata. This team does not write one.
Data catalog || A data catalog is a product that indexes assets. Naming one does not install it. The artifact store holds governance artifacts whether or not a catalog product exists.
Data dictionary || A data dictionary lists fields and their technical meaning. It is not the business glossary, and a dictionary row is not an approved metric definition.
Lineage || Lineage is the path from a source to a use. Pipeline lineage is a record the data-engineering peer writes. Semantic lineage is the set of approved inputs a metric definition names. This team cites pipeline lineage as evidence and governs semantic lineage in the definition. A break between them is a conflict or a finding. It does not recertify the metric and it does not edit either side.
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
Legal hold || A legal hold is counsel's instruction to suspend disposition for named records. This team may cite a hold id. It does not issue the hold, lift it, or decide what the hold covers. Naming a dispute does not create a hold.
Personal data breach || A personal data breach is a breach of security leading to destruction, loss, alteration, or unauthorized disclosure of or access to personal data. Incident command, regulator notice, and notice to people are not this team. The team may attach a governance issue and an evidence pack. It does not declare the incident closed.

maturity
Governance maturity model || A governance maturity model scores how developed a program is. The score does not publish an artifact, certify a metric, or close a gap.
Data quality maturity || Data quality maturity is a score of quality practice. The score does not change a quality rule and does not certify a metric.
"""
