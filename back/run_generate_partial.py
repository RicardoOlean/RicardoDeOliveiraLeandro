from generate_deliverables import write_sql, build_document, DOC_PATH, DER_PATH, SQL_PATH

# Atualiza apenas o SQL e o documento usando o DER já existente (não depende de matplotlib)
write_sql(SQL_PATH)
build_document(DOC_PATH, DER_PATH)
print('Deliverables updated (partial runner).')
