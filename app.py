import sqlite3

connect = sqlite3.connect("Giba/banco.db")
conexao = connect.cursor()

conexao.execute("""
    CREATE TABLE IF NOT EXISTS empresa (
        empresa TEXT NOT NULL,
        data_inico DATE NOT NULL,
        data_final DATE NOT NULL,
        saldo_banco INTEGER NOT NULL,
        orcamento INTEGER NOT NULL
    )
""")

registros = [
    ("Alfa Construcoes", "2026-01-05", "2026-06-30", 150000, 25000),
    ("Beta Tecnologia", "2026-01-10", "2026-07-10", 220000, 40000),
    ("Gamma Alimentos", "2026-02-01", "2026-08-01", 180000, 32000),
    ("Delta Transportes", "2026-02-15", "2026-09-15", 300000, 55000),
    ("Epsilon Saude", "2026-03-01", "2026-09-30", 275000, 48000),
    ("Zeta Educacao", "2026-03-10", "2026-10-10", 125000, 20000),
    ("Eta Comercio", "2026-04-01", "2026-10-31", 195000, 35000),
    ("Theta Energia", "2026-04-15", "2026-11-15", 410000, 75000),
    ("Iota Consultoria", "2026-05-01", "2026-11-30", 160000, 28000),
    ("Kappa Moda", "2026-05-10", "2026-12-10", 140000, 22000),
    ("Lambda Logistica", "2026-06-01", "2026-12-31", 350000, 62000),
    ("Mu Agricultura", "2026-06-15", "2027-01-15", 290000, 50000),
    ("Nu Comunicacao", "2026-07-01", "2027-01-31", 175000, 30000),
    ("Xi Industria", "2026-07-10", "2027-02-10", 500000, 90000),
    ("Omicron Turismo", "2026-08-01", "2027-02-28", 210000, 38000),
    ("Pi Seguranca", "2026-08-15", "2027-03-15", 230000, 42000),
    ("Rho Servicos", "2026-09-01", "2027-03-31", 155000, 27000),
    ("Sigma Imobiliaria", "2026-09-10", "2027-04-10", 600000, 110000),
    ("Tau Eventos", "2026-10-01", "2027-04-30", 130000, 18000),
    ("Upsilon Software", "2026-10-15", "2027-05-15", 320000, 58000),
]

conexao.executemany("""
    INSERT INTO empresa (empresa, data_inico, data_final, saldo_banco, orcamento)
    SELECT ?, ?, ?, ?, ?
    WHERE NOT EXISTS (
        SELECT 1 FROM empresa WHERE empresa = ?
    )
""", [registro + (registro[0],) for registro in registros])

connect.commit()
connect.close()
