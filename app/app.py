from flask import Flask

app = Flask(__name__)


HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Pipeline CI/CD DevOps - Despliegue Exitoso</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-color: #0f172a;
            color: #f8fafc;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            min-height: 100vh;
            margin: 0;
            padding: 20px;
        }
        h1 {
            color: #38bdf8;
            margin-bottom: 10px;
            font-size: 2rem;
            text-align: center;
        }
        p.subtitle {
            color: #94a3b8;
            margin-bottom: 30px;
            text-align: center;
        }
        .pipeline-container {
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            align-items: center;
            gap: 15px;
            max-width: 1000px;
            background-color: #1e293b;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 10px 25px rgba(0,0,0,0.5);
            border: 1px solid #334155;
        }
        .step {
            background-color: #0f172a;
            border: 2px solid #38bdf8;
            border-radius: 8px;
            padding: 15px 20px;
            text-align: center;
            min-width: 140px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.3);
        }
        .step-icon {
            font-size: 24px;
            margin-bottom: 8px;
        }
        .step-title {
            font-weight: bold;
            font-size: 0.95rem;
            color: #f1f5f9;
        }
        .step-desc {
            font-size: 0.75rem;
            color: #94a3b8;
            margin-top: 4px;
        }
        .arrow {
            color: #38bdf8;
            font-size: 20px;
            font-weight: bold;
        }
        @media (max-width: 768px) {
            .pipeline-container {
                flex-direction: column;
            }
            .arrow {
                transform: rotate(90deg);
            }
        }
        .footer {
            margin-top: 30px;
            font-size: 0.85rem;
            color: #64748b;
        }
	.pipeline-container {
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            align-items: center;
            gap: 15px;
            max-width: 750px; /* <--- Cambiar a 750px fuerza el diseño 3x2 */
            background-color: #1e293b;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 10px 25px rgba(0,0,0,0.5);
            border: 1px solid #334155;
        }
    </style>
</head>
<body>

    <h1>🚀 ¡Despliegue Exitoso!</h1>
    <p class="subtitle">Flujo de Automatización CI/CD ejecutado paso a paso:</p>

    <div class="pipeline-container">
        
        <div class="step">
            <div class="step-icon">💻</div>
            <div class="step-title">1. Local Dev</div>
            <div class="step-desc">Código + Git</div>
        </div>

        <div class="arrow">➔</div>

        <div class="step">
            <div class="step-icon">🐙</div>
            <div class="step-title">2. GitHub</div>
            <div class="step-desc">Repositorio Remoto</div>
        </div>

        <div class="arrow">➔</div>

        <div class="step">
            <div class="step-icon">⚙️</div>
            <div class="step-title">3. Jenkins</div>
            <div class="step-desc">Pipeline CI/CD</div>
        </div>

        <div class="arrow">➔</div>

        <div class="step">
            <div class="step-icon">📦</div>
            <div class="step-title">4. AWS ECR</div>
            <div class="step-desc">Registro Docker</div>
        </div>

        <div class="arrow">➔</div>

        <div class="step">
            <div class="step-icon">🛠️</div>
            <div class="step-title">5. Ansible</div>
            <div class="step-desc">Despliegue SSH</div>
        </div>

        <div class="arrow">➔</div>

        <div class="step" style="border-color: #4ade80;">
            <div class="step-icon">🐳</div>
            <div class="step-title">6. Docker EC2</div>
            <div class="step-desc" style="color: #4ade80;">App Activa</div>
        </div>

    </div>

    <div class="footer">
        Infraestructura provista con Terraform | Servidor AWS EC2
    </div>

</body>
</html>
"""

@app.route("/")
def hello():
    return HTML_TEMPLATE

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)



