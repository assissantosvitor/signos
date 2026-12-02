from datetime import datetime
import random
from threading import Timer
import webbrowser
from flask import Flask, render_template_string, request

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>✨ AstroVibe | Portal Cósmico</title>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;500;700;900&display=swap" rel="stylesheet">
    <script src="https://cdn.jsdelivr.net/npm/canvas-confetti@1.6.0/dist/confetti.browser.min.js"></script>
    <style>
        :root {
            --primary: {{ dados.cor_primaria if dados else '#8c52ff' }};
            --secondary: {{ dados.cor_secundaria if dados else '#ff61d2' }};
            --cyan: #00f2fe;
            --bg-dark: #0b0c10;
            --card-bg: rgba(25, 27, 38, 0.8);
        }

        * { box-sizing: border-box; }

        body {
            font-family: 'Outfit', sans-serif;
            background: radial-gradient(ellipse at bottom, #1b2735 0%, #090a0f 100%);
            color: #ffffff;
            min-height: 100vh;
            margin: 0;
            display: flex;
            flex-direction: column;
            align-items: center;
            overflow-x: hidden;
            position: relative;
        }

        .stars {
            position: fixed;
            top: 0; left: 0; width: 100%; height: 100%;
            pointer-events: none;
            background-image: 
                radial-gradient(2px 2px at 20px 30px, #eee, rgba(0,0,0,0)),
                radial-gradient(2px 2px at 40px 70px, #fff, rgba(0,0,0,0)),
                radial-gradient(2px 2px at 50px 160px, #ddd, rgba(0,0,0,0)),
                radial-gradient(2px 2px at 90px 40px, #fff, rgba(0,0,0,0)),
                radial-gradient(2px 2px at 130px 80px, #fff, rgba(0,0,0,0));
            background-repeat: repeat;
            background-size: 200px 200px;
            animation: twinkle 4s infinite alternate;
            z-index: 0;
        }

        @keyframes twinkle {
            0% { opacity: 0.4; }
            100% { opacity: 1; }
        }

        nav {
            width: 100%;
            padding: 16px 40px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            z-index: 2;
            border-bottom: 1px solid rgba(255,255,255,0.08);
            backdrop-filter: blur(10px);
            flex-wrap: wrap;
            gap: 15px;
        }

        .logo {
            font-size: 1.6rem;
            font-weight: 900;
            background: linear-gradient(90deg, var(--secondary), var(--primary), #00d2ff);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            letter-spacing: 1px;
        }

        .moon-pill {
            background: rgba(255, 255, 255, 0.08);
            border: 1px solid rgba(255, 255, 255, 0.15);
            padding: 6px 14px;
            border-radius: 20px;
            font-size: 0.85rem;
            color: #e2e8f0;
            display: flex;
            align-items: center;
            gap: 6px;
        }

        .tabs {
            display: flex;
            gap: 8px;
            background: rgba(0,0,0,0.45);
            padding: 6px;
            border-radius: 16px;
            border: 1px solid rgba(255,255,255,0.1);
        }

        .tab-btn {
            background: transparent;
            color: #a0a8c0;
            border: none;
            padding: 9px 18px;
            border-radius: 12px;
            font-family: 'Outfit', sans-serif;
            font-size: 0.92rem;
            font-weight: 700;
            cursor: pointer;
            transition: all 0.25s ease;
        }

        .tab-btn:hover { color: #fff; }

        .tab-btn.active {
            background: linear-gradient(45deg, var(--primary), var(--secondary));
            color: #fff;
            box-shadow: 0 4px 15px rgba(140, 82, 255, 0.4);
        }

        .container {
            z-index: 2;
            width: 100%;
            max-width: 780px;
            padding: 30px 20px;
            display: flex;
            flex-direction: column;
            align-items: center;
        }

        .tab-content {
            display: none;
            width: 100%;
            animation: fadeIn 0.4s ease;
        }

        .tab-content.active { display: block; }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }

        .search-box {
            background: var(--card-bg);
            backdrop-filter: blur(16px);
            border: 1px solid rgba(255, 255, 255, 0.12);
            padding: 30px;
            border-radius: 24px;
            width: 100%;
            text-align: center;
            box-shadow: 0 20px 50px rgba(0,0,0,0.5);
        }

        h1 { margin: 0 0 8px 0; font-size: 1.9rem; }
        p.subtitle { color: #a0a8c0; margin-bottom: 24px; }

        .form-group {
            display: flex;
            gap: 15px;
            justify-content: center;
            align-items: flex-end;
            flex-wrap: wrap;
        }

        .input-wrapper {
            display: flex;
            flex-direction: column;
            text-align: left;
            gap: 6px;
        }

        .input-wrapper label {
            font-size: 0.85rem;
            color: #a0a8c0;
            font-weight: 500;
            margin-left: 4px;
        }

        input[type="date"] {
            padding: 13px 18px;
            border-radius: 14px;
            border: 2px solid rgba(255,255,255,0.12);
            background: rgba(0,0,0,0.45);
            color: white;
            font-family: 'Outfit', sans-serif;
            font-size: 1.05rem;
            outline: none;
            transition: 0.3s;
        }

        input[type="date"]:focus {
            border-color: var(--secondary);
            box-shadow: 0 0 15px rgba(255, 97, 210, 0.4);
        }

        button.action-btn {
            padding: 14px 28px;
            border-radius: 14px;
            border: none;
            background: linear-gradient(45deg, var(--primary), var(--secondary));
            color: white;
            font-family: 'Outfit', sans-serif;
            font-size: 1.05rem;
            font-weight: 700;
            cursor: pointer;
            box-shadow: 0 8px 25px rgba(140, 82, 255, 0.4);
            transition: all 0.2s ease;
        }

        button.action-btn:hover {
            transform: scale(1.04);
            box-shadow: 0 10px 30px rgba(255, 97, 210, 0.6);
        }

        button.action-btn:active { transform: scale(0.97); }

        /* Histórico Rápido */
        .history-bar {
            margin-top: 22px;
            padding-top: 16px;
            border-top: 1px solid rgba(255,255,255,0.08);
            display: none;
            flex-direction: column;
            align-items: center;
            gap: 10px;
        }

        .history-header {
            font-size: 0.82rem;
            color: #a0a8c0;
            display: flex;
            align-items: center;
            gap: 10px;
        }

        .clear-btn {
            background: none;
            border: none;
            color: var(--secondary);
            font-size: 0.8rem;
            cursor: pointer;
            text-decoration: underline;
            font-family: 'Outfit', sans-serif;
        }

        .history-chips {
            display: flex;
            gap: 8px;
            flex-wrap: wrap;
            justify-content: center;
        }

        .chip {
            background: rgba(255,255,255,0.08);
            border: 1px solid rgba(255,255,255,0.15);
            color: #fff;
            padding: 6px 14px;
            border-radius: 20px;
            font-size: 0.85rem;
            cursor: pointer;
            transition: 0.2s;
            font-family: 'Outfit', sans-serif;
        }

        .chip:hover {
            background: rgba(140, 82, 255, 0.35);
            border-color: var(--primary);
            transform: translateY(-2px);
        }

        /* Dashboard de Resultados */
        .result-dashboard {
            width: 100%;
            margin-top: 28px;
            animation: popUp 0.6s cubic-bezier(0.16, 1, 0.3, 1) forwards;
        }

        @keyframes popUp {
            0% { opacity: 0; transform: translateY(30px) scale(0.95); }
            100% { opacity: 1; transform: translateY(0) scale(1); }
        }

        .hero-sign {
            background: linear-gradient(135deg, rgba(140, 82, 255, 0.22), rgba(255, 97, 210, 0.18));
            border: 1px solid var(--secondary);
            border-radius: 24px;
            padding: 30px;
            text-align: center;
            margin-bottom: 20px;
            position: relative;
        }

        .share-btn {
            margin-top: 18px;
            background: rgba(255, 255, 255, 0.12);
            border: 1px solid rgba(255, 255, 255, 0.25);
            color: #fff;
            padding: 10px 20px;
            border-radius: 12px;
            font-family: 'Outfit', sans-serif;
            font-size: 0.92rem;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.2s ease;
            display: inline-flex;
            align-items: center;
            gap: 8px;
        }

        .share-btn:hover {
            background: rgba(0, 242, 254, 0.2);
            border-color: var(--cyan);
            transform: scale(1.03);
        }

        .sign-emoji {
            font-size: 4.5rem;
            display: block;
            margin-bottom: 5px;
            filter: drop-shadow(0 0 20px rgba(255,255,255,0.4));
            animation: float 3s ease-in-out infinite;
        }

        @keyframes float {
            0%, 100% { transform: translateY(0px); }
            50% { transform: translateY(-10px); }
        }

        .sign-title {
            font-size: 2.4rem;
            font-weight: 900;
            margin: 0;
            text-transform: uppercase;
            letter-spacing: 2px;
        }

        .badges {
            display: flex;
            justify-content: center;
            gap: 10px;
            margin: 15px 0;
            flex-wrap: wrap;
        }

        .badge {
            background: rgba(255,255,255,0.12);
            padding: 6px 14px;
            border-radius: 20px;
            font-size: 0.9rem;
            font-weight: 500;
        }

        .desc {
            font-size: 1.08rem;
            line-height: 1.6;
            color: #e2e8f0;
            max-width: 600px;
            margin: 15px auto 0;
        }

        .oracle-box {
            margin-top: 20px;
            padding: 16px 22px;
            background: rgba(0, 242, 254, 0.1);
            border-left: 4px solid var(--cyan);
            border-radius: 12px;
            font-style: italic;
            color: #e0f7fa;
            text-align: left;
        }

        .grid-cards {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
            gap: 15px;
        }

        .mini-card {
            background: var(--card-bg);
            border: 1px solid rgba(255,255,255,0.1);
            border-radius: 18px;
            padding: 20px;
            text-align: center;
            transition: 0.3s;
        }

        .mini-card:hover {
            border-color: var(--primary);
            transform: translateY(-4px);
        }

        .mini-card h3 {
            margin: 0 0 8px 0;
            font-size: 0.85rem;
            color: #a0a8c0;
            text-transform: uppercase;
            letter-spacing: 1px;
        }

        .mini-card .value {
            font-size: 1.4rem;
            font-weight: 700;
            color: #fff;
        }

        .energy-bar-bg {
            width: 100%;
            height: 12px;
            background: rgba(255,255,255,0.1);
            border-radius: 10px;
            margin-top: 10px;
            overflow: hidden;
        }

        .energy-bar-fill {
            height: 100%;
            background: linear-gradient(90deg, #00f2fe, #4facfe, var(--secondary));
            border-radius: 10px;
            width: {{ dados.energia if dados else 0 }}%;
        }

        /* Carta de Tarô 3D Flip */
        .tarot-stage {
            perspective: 1000px;
            width: 260px;
            height: 360px;
            margin: 25px auto;
            cursor: pointer;
        }

        .tarot-card {
            width: 100%;
            height: 100%;
            position: relative;
            transform-style: preserve-3d;
            transition: transform 0.8s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        }

        .tarot-card.flipped {
            transform: rotateY(180deg);
        }

        .tarot-face {
            position: absolute;
            width: 100%;
            height: 100%;
            backface-visibility: hidden;
            border-radius: 22px;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            padding: 25px;
            box-shadow: 0 15px 35px rgba(0,0,0,0.6);
        }

        .tarot-back {
            background: linear-gradient(135deg, #2b1055, #7597de);
            border: 3px solid #ffd700;
        }

        .tarot-front {
            background: linear-gradient(160deg, #1e1b2e, #2d1b4e);
            border: 3px solid var(--cyan);
            transform: rotateY(180deg);
        }

        /* Match Cósmico */
        .match-versus {
            display: flex;
            justify-content: center;
            align-items: center;
            gap: 25px;
            margin-bottom: 15px;
            flex-wrap: wrap;
        }

        .match-person {
            background: rgba(0,0,0,0.3);
            padding: 15px 25px;
            border-radius: 18px;
            border: 1px solid rgba(255,255,255,0.1);
            min-width: 150px;
        }

        .match-score {
            font-size: 3.5rem;
            font-weight: 900;
            background: linear-gradient(90deg, #ff61d2, #00f2fe);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin: 10px 0;
        }
    </style>
</head>
<body>
    <div class="stars"></div>

    <nav>
        <div class="logo">✨ ASTROVIBE</div>
        
        <div class="tabs">
            <button class="tab-btn {{ 'active' if aba_ativa == 'perfil' else '' }}" onclick="mudarAba('perfil', this)">🔮 Perfil</button>
            <button class="tab-btn {{ 'active' if aba_ativa == 'tarot' else '' }}" onclick="mudarAba('tarot', this)">🃏 Tarô</button>
            <button class="tab-btn {{ 'active' if aba_ativa == 'match' else '' }}" onclick="mudarAba('match', this)">💘 Match</button>
        </div>

        <div class="moon-pill" title="Fase lunar atual">
            {{ lua_atual }}
        </div>
    </nav>

    <div class="container">
        <!-- ABA 1: MEU PERFIL ASTRAL -->
        <div id="aba-perfil" class="tab-content {{ 'active' if aba_ativa == 'perfil' else '' }}">
            <div class="search-box">
                <h1>Descubra sua Energia Cósmica</h1>
                <p class="subtitle">Insira sua data de nascimento para desbloquear seu perfil astral e a mensagem do oráculo</p>
                
                <form id="form-perfil" method="POST" class="form-group">
                    <input type="hidden" name="acao" value="perfil">
                    <div class="input-wrapper">
                        <label>Sua Data de Nascimento</label>
                        <input type="date" id="input-data-perfil" name="data" required value="{{ data_selecionada }}">
                    </div>
                    <button type="submit" class="action-btn">🚀 Revelar Agora</button>
                </form>

                <div id="history-container" class="history-bar">
                    <div class="history-header">
                        <span>🕒 Consultas recentes:</span>
                        <button type="button" class="clear-btn" onclick="limparHistorico()">Limpar</button>
                    </div>
                    <div id="history-chips" class="history-chips"></div>
                </div>
            </div>

            {% if dados %}
            <div class="result-dashboard">
                <div class="hero-sign">
                    <span class="sign-emoji">{{ dados.emoji }}</span>
                    <h2 class="sign-title">{{ dados.nome }}</h2>
                    
                    <div class="badges">
                        <span class="badge">🔥 Elemento: {{ dados.elemento }}</span>
                        <span class="badge">🪐 Regente: {{ dados.planeta }}</span>
                        <span class="badge">🐉 Horóscopo Chinês: {{ dados.chines }}</span>
                    </div>

                    <p class="desc">{{ dados.descricao }}</p>

                    <div class="oracle-box">
                        <strong>🔮 Oráculo do Dia:</strong> "{{ dados.frase }}"
                    </div>

                    <button type="button" class="share-btn" onclick="copiarTexto(this, '✨ Meu Perfil AstroVibe ✨\nSigno: {{ dados.nome }} {{ dados.emoji }}\nElemento: {{ dados.elemento }} | Chinês: {{ dados.chines }}\n⚡ Vibe hoje: {{ dados.energia }}%\n🍀 Números da sorte: {{ dados.numeros }}\n🔮 Oráculo: {{ dados.frase }}')">
                        📋 Compartilhar Resultado
                    </button>
                </div>

                <div class="grid-cards">
                    <div class="mini-card">
                        <h3>⚡ Vibe Cósmica Hoje</h3>
                        <div class="value">{{ dados.energia }}%</div>
                        <div class="energy-bar-bg">
                            <div class="energy-bar-fill"></div>
                        </div>
                    </div>

                    <div class="mini-card">
                        <h3>🍀 Números da Sorte</h3>
                        <div class="value" style="color: #00f2fe;">{{ dados.numeros }}</div>
                    </div>

                    <div class="mini-card">
                        <h3>💘 Melhores Matches</h3>
                        <div class="value" style="color: #ff61d2;">{{ dados.match }}</div>
                    </div>
                </div>
            </div>
            {% endif %}
        </div>

        <!-- ABA 2: CARTA DE TARÔ INTERATIVA -->
        <div id="aba-tarot" class="tab-content {{ 'active' if aba_ativa == 'tarot' else '' }}">
            <div class="search-box">
                <h1>🃏 Carta do Destino</h1>
                <p class="subtitle">Concentre-se em uma pergunta e clique na carta abaixo para virá-la</p>

                <div class="tarot-stage" onclick="virarCarta()">
                    <div id="carta-elemento" class="tarot-card">
                        <div class="tarot-face tarot-back">
                            <div style="font-size: 3.5rem; margin-bottom: 10px;">✨🌙✨</div>
                            <strong style="letter-spacing: 2px; color: #ffd700;">TOQUE PARA REVELAR</strong>
                        </div>
                        <div class="tarot-face tarot-front">
                            <div id="tarot-emoji" style="font-size: 3.8rem; margin-bottom: 8px;">🌟</div>
                            <h3 id="tarot-nome" style="margin: 0 0 10px 0; color: #00f2fe; font-size: 1.4rem;">A Estrela</h3>
                            <p id="tarot-msg" style="font-size: 0.95rem; color: #e2e8f0; line-height: 1.4; margin: 0;">
                                Esperança renovada e alinhamento espiritual.
                            </p>
                        </div>
                    </div>
                </div>

                <button type="button" class="share-btn" onclick="embaralharNovaCarta()">🔄 Sortear Outra Carta</button>
            </div>
        </div>

        <!-- ABA 3: MATCH CÓSMICO -->
        <div id="aba-match" class="tab-content {{ 'active' if aba_ativa == 'match' else '' }}">
            <div class="search-box">
                <h1>💘 Compatibilidade Astral</h1>
                <p class="subtitle">Coloque duas datas de nascimento e descubra a sintonia entre os signos</p>
                
                <form method="POST" class="form-group">
                    <input type="hidden" name="acao" value="match">
                    <div class="input-wrapper">
                        <label>Pessoa 1</label>
                        <input type="date" name="data1" required value="{{ data1 }}">
                    </div>
                    <div class="input-wrapper">
                        <label>Pessoa 2</label>
                        <input type="date" name="data2" required value="{{ data2 }}">
                    </div>
                    <button type="submit" class="action-btn">⚡ Calcular Sintonia</button>
                </form>
            </div>

            {% if match_dados %}
            <div class="result-dashboard">
                <div class="hero-sign">
                    <div class="match-versus">
                        <div class="match-person">
                            <div style="font-size: 2.5rem;">{{ match_dados.s1_emoji }}</div>
                            <strong>{{ match_dados.s1_nome }}</strong>
                            <div style="font-size: 0.85rem; color: #a0a8c0;">{{ match_dados.s1_elem }}</div>
                        </div>
                        <div style="font-size: 2rem;">💫</div>
                        <div class="match-person">
                            <div style="font-size: 2.5rem;">{{ match_dados.s2_emoji }}</div>
                            <strong>{{ match_dados.s2_nome }}</strong>
                            <div style="font-size: 0.85rem; color: #a0a8c0;">{{ match_dados.s2_elem }}</div>
                        </div>
                    </div>

                    <div style="font-size: 0.9rem; text-transform: uppercase; letter-spacing: 2px; color: #a0a8c0;">Sintonia Cósmica</div>
                    <div class="match-score">{{ match_dados.porcentagem }}%</div>
                    <h3 style="margin: 0 0 10px 0; color: #ff61d2;">{{ match_dados.titulo }}</h3>
                    <p class="desc">{{ match_dados.veredito }}</p>

                    <button type="button" class="share-btn" onclick="copiarTexto(this, '💘 Match Cósmico AstroVibe 💘\n{{ match_dados.s1_nome }} {{ match_dados.s1_emoji }} + {{ match_dados.s2_nome }} {{ match_dados.s2_emoji }}\n🔥 Sintonia: {{ match_dados.porcentagem }}% — {{ match_dados.titulo }}\n{{ match_dados.veredito }}')">
                        📋 Compartilhar Match
                    </button>
                </div>
            </div>
            {% endif %}
        </div>
    </div>

    <script>
        // Sintetizador de som mágico (sem arquivos externos)
        function tocarSomMagico() {
            try {
                const ctx = new (window.AudioContext || window.webkitAudioContext)();
                const notas = [523.25, 659.25, 783.99, 1046.50]; // Acorde Dó Maior brilhante
                notas.forEach((freq, i) => {
                    const osc = ctx.createOscillator();
                    const gain = ctx.createGain();
                    osc.type = 'sine';
                    osc.frequency.setValueAtTime(freq, ctx.currentTime + i * 0.06);
                    gain.gain.setValueAtTime(0.08, ctx.currentTime + i * 0.06);
                    gain.gain.exponentialRampToValueAtTime(0.0001, ctx.currentTime + i * 0.06 + 0.5);
                    osc.connect(gain);
                    gain.connect(ctx.destination);
                    osc.start(ctx.currentTime + i * 0.06);
                    osc.stop(ctx.currentTime + i * 0.06 + 0.5);
                });
            } catch (e) {}
        }

        function mudarAba(abaId, btn) {
            document.querySelectorAll('.tab-content').forEach(el => el.classList.remove('active'));
            document.querySelectorAll('.tab-btn').forEach(el => el.classList.remove('active'));
            document.getElementById('aba-' + abaId).classList.add('active');
            btn.classList.add('active');
        }

        // Lógica do Tarô Interativo
        const cartasTaro = [
            { emoji: "🧙‍♂️", nome: "O Mago", msg: "Você já tem todas as ferramentas na mão para fazer acontecer. Dê o primeiro passo hoje!" },
            { emoji: "🌟", nome: "A Estrela", msg: "Um ciclo de sorte, cura e inspiração está se abrindo. Confie no seu brilho." },
            { emoji: "☀️", nome: "O Sol", msg: "Clareza total, vitalidade e conquistas à vista. O momento é de celebrar!" },
            { emoji: "🎡", nome: "A Roda da Fortuna", msg: "Uma reviravolta positiva está a caminho. Esteja pronto para agarrar a chance." },
            { emoji: "🦁", nome: "A Força", msg: "Sua coragem e inteligência emocional vão superar qualquer obstáculo hoje." },
            { emoji: "🚀", nome: "O Carro", msg: "Foco e velocidade! Mantenha as mãos no volante e avance sem olhar para trás." }
        ];

        let cartaVirada = false;

        function sortearConteudoCarta() {
            const c = cartasTaro[Math.floor(Math.random() * cartasTaro.length)];
            document.getElementById('tarot-emoji').textContent = c.emoji;
            document.getElementById('tarot-nome').textContent = c.nome;
            document.getElementById('tarot-msg').textContent = c.msg;
        }

        function virarCarta() {
            const el = document.getElementById('carta-elemento');
            if (!cartaVirada) {
                sortearConteudoCarta();
                el.classList.add('flipped');
                cartaVirada = true;
                tocarSomMagico();
                confetti({ particleCount: 60, spread: 60, origin: { y: 0.6 } });
            }
        }

        function embaralharNovaCarta() {
            const el = document.getElementById('carta-elemento');
            el.classList.remove('flipped');
            cartaVirada = false;
        }

        function copiarTexto(btn, texto) {
            navigator.clipboard.writeText(texto).then(() => {
                const original = btn.innerHTML;
                btn.innerHTML = "✅ Copiado para a área de transferência!";
                btn.style.borderColor = "#00f2fe";
                setTimeout(() => {
                    btn.innerHTML = original;
                    btn.style.borderColor = "";
                }, 2500);
            });
        }

        function carregarHistorico() {
            const historico = JSON.parse(localStorage.getItem('astrovibe_historico') || '[]');
            const container = document.getElementById('history-container');
            const chipsDiv = document.getElementById('history-chips');
            
            if (historico.length === 0) {
                container.style.display = 'none';
                return;
            }

            container.style.display = 'flex';
            chipsDiv.innerHTML = '';

            historico.forEach(item => {
                const btn = document.createElement('button');
                btn.type = 'button';
                btn.className = 'chip';
                btn.textContent = `${item.emoji} ${item.signo} (${item.dataFormatada})`;
                btn.onclick = () => {
                    document.getElementById('input-data-perfil').value = item.dataIso;
                    document.getElementById('form-perfil').submit();
                };
                chipsDiv.appendChild(btn);
            });
        }

        function salvarNoHistorico(dataIso, signo, emoji) {
            if (!dataIso || !signo) return;
            const partes = dataIso.split('-');
            const dataFormatada = `${partes[2]}/${partes[1]}/${partes[0]}`;
            
            let historico = JSON.parse(localStorage.getItem('astrovibe_historico') || '[]');
            historico = historico.filter(item => item.dataIso !== dataIso);
            historico.unshift({ dataIso, dataFormatada, signo, emoji });
            if (historico.length > 5) historico.pop();
            
            localStorage.setItem('astrovibe_historico', JSON.stringify(historico));
        }

        function limparHistorico() {
            localStorage.removeItem('astrovibe_historico');
            carregarHistorico();
        }

        window.onload = function() {
            {% if dados %}
                salvarNoHistorico("{{ data_selecionada }}", "{{ dados.nome }}", "{{ dados.emoji }}");
            {% endif %}
            
            carregarHistorico();

            {% if dados or match_dados %}
                tocarSomMagico();
                confetti({
                    particleCount: 100,
                    spread: 75,
                    origin: { y: 0.6 },
                    colors: ['{{ dados.cor_primaria if dados else "#8c52ff" }}', '{{ dados.cor_secundaria if dados else "#ff61d2" }}', '#00f2fe', '#ffffff']
                });
            {% endif %}
        };
    </script>
</body>
</html>
"""

CORES_ELEMENTO = {
    "Fogo": ("#ff4b2b", "#ff9068"),
    "Terra": ("#11998e", "#38ef7d"),
    "Ar": ("#00c6ff", "#0072ff"),
    "Água": ("#8c52ff", "#ff61d2"),
}

INFO_SIGNOS = {
    "Capricórnio": {
        "emoji": "♑",
        "elemento": "Terra",
        "planeta": "Saturno",
        "match": "Câncer & Touro",
        "descricao": (
            "Ambicioso, focado e imparável. Você tem a mentalidade de quem"
            " constrói impérios passo a passo e não desiste até chegar ao topo."
        ),
    },
    "Aquário": {
        "emoji": "♒",
        "elemento": "Ar",
        "planeta": "Urano",
        "match": "Leão & Gêmeos",
        "descricao": (
            "Visionário, criativo e fora da caixa. Sua mente vive no futuro e"
            " você valoriza sua liberdade e autenticidade acima de tudo."
        ),
    },
    "Peixes": {
        "emoji": "♓",
        "elemento": "Água",
        "planeta": "Netuno",
        "match": "Virgem & Escorpião",
        "descricao": (
            "Intuitivo, artístico e profundamente empático. Você capta as"
            " energias ao redor como ninguém e tem uma imaginação sem limites."
        ),
    },
    "Áries": {
        "emoji": "♈",
        "elemento": "Fogo",
        "planeta": "Marte",
        "match": "Libra & Sagitário",
        "descricao": (
            "Energia pura, coragem e iniciativa! Você nasceu para liderar,"
            " começar projetos e enfrentar qualquer desafio de frente."
        ),
    },
    "Touro": {
        "emoji": "♉",
        "elemento": "Terra",
        "planeta": "Vênus",
        "match": "Escorpião & Capricórnio",
        "descricao": (
            "Determinado, leal e amante das coisas boas da vida. Quando você"
            " coloca uma meta na cabeça, nada tira você do caminho."
        ),
    },
    "Gêmeos": {
        "emoji": "♊",
        "elemento": "Ar",
        "planeta": "Mercúrio",
        "match": "Sagitário & Aquário",
        "descricao": (
            "Comunicativo, curioso e versátil. Sua mente trabalha a mil por"
            " hora e você se adapta a qualquer ambiente ou conversa."
        ),
    },
    "Câncer": {
        "emoji": "♋",
        "elemento": "Água",
        "planeta": "Lua",
        "match": "Capricórnio & Peixes",
        "descricao": (
            "Protetor, intuitivo e com uma memória impecável. Você cria laços"
            " verdadeiros e tem uma força emocional gigante."
        ),
    },
    "Leão": {
        "emoji": "♌",
        "elemento": "Fogo",
        "planeta": "Sol",
        "match": "Aquário & Áries",
        "descricao": (
            "Carismático, generoso e magnético. Onde você chega, a energia do"
            " ambiente muda — você nasceu para brilhar e inspirar pessoas."
        ),
    },
    "Virgem": {
        "emoji": "♍",
        "elemento": "Terra",
        "planeta": "Mercúrio",
        "match": "Peixes & Touro",
        "descricao": (
            "Analítico, observador e mestre em resolver problemas. Você enxerga"
            " detalhes que passam despercebidos por todo mundo."
        ),
    },
    "Libra": {
        "emoji": "♎",
        "elemento": "Ar",
        "planeta": "Vênus",
        "match": "Áries & Gêmeos",
        "descricao": (
            "Diplomático, estiloso e movido pela harmonia. Você tem um senso"
            " estético apurado e facilidade para conectar pessoas."
        ),
    },
    "Escorpião": {
        "emoji": "♏",
        "elemento": "Água",
        "planeta": "Plutão",
        "match": "Touro & Câncer",
        "descricao": (
            "Intenso, estratégico e misterioso. Você não faz nada pela metade"
            " e tem um poder incrível de se reinventar."
        ),
    },
    "Sagitário": {
        "emoji": "♐",
        "elemento": "Fogo",
        "planeta": "Júpiter",
        "match": "Gêmeos & Leão",
        "descricao": (
            "Aventureiro, otimista e expansivo. Você busca conhecimento,"
            " liberdade e experiências que expandam seus horizontes."
        ),
    },
}

FRASES_ORACULO = [
    (
        "Uma oportunidade inesperada vai cruzar seu caminho hoje — confie na"
        " sua primeira intuição."
    ),
    (
        "O universo está alinhando uma resposta que você espera há semanas."
        " Mantenha a mente aberta."
    ),
    (
        "Sua energia criativa está no pico: tire aquela ideia do papel ainda"
        " hoje."
    ),
    (
        "Alguém próximo admira muito a sua autenticidade, mesmo sem dizer em"
        " voz alta."
    ),
    (
        "Um pequeno ajuste na sua rotina vai destravar uma grande conquista nos"
        " próximos dias."
    ),
    (
        "Não tenha medo de dizer 'não' para o que drena sua energia; o melhor"
        " está chegando."
    ),
    (
        "Coincidências não existem hoje: preste atenção nos sinais e nas"
        " conversas ao seu redor."
    ),
]


def calcular_fase_lua() -> str:
    # Cálculo aproximado do ciclo lunar de 29.53 dias
    ref_lua_nova = datetime(2000, 1, 6, 18, 14)
    dias = (datetime.now() - ref_lua_nova).total_seconds() / 86400.0
    ciclo = (dias % 29.53058867) / 29.53058867

    if ciclo < 0.0625 or ciclo >= 0.9375:
        return "🌑 Lua Nova"
    elif ciclo < 0.25:
        return "🌒 Lua Crescente"
    elif ciclo < 0.4375:
        return "🌓 Quarto Crescente"
    elif ciclo < 0.5625:
        return "🌕 Lua Cheia"
    elif ciclo < 0.75:
        return "🌖 Lua Minguante"
    else:
        return "🌘 Quarto Minguante"


def calcular_signo(dia: int, mes: int) -> str:
    limites = [
        ((1, 20), "Capricórnio"),
        ((2, 18), "Aquário"),
        ((3, 20), "Peixes"),
        ((4, 20), "Áries"),
        ((5, 20), "Touro"),
        ((6, 20), "Gêmeos"),
        ((7, 22), "Câncer"),
        ((8, 22), "Leão"),
        ((9, 22), "Virgem"),
        ((10, 22), "Libra"),
        ((11, 21), "Escorpião"),
        ((12, 21), "Sagitário"),
        ((12, 31), "Capricórnio"),
    ]
    for data_limite, nome in limites:
        if (mes, dia) <= data_limite:
            return nome
    return "Capricórnio"


def calcular_signo_chines(ano: int) -> str:
    animais = [
        "Macaco 🐒",
        "Galo 🐓",
        "Cão 🐕",
        "Porco 🐖",
        "Rato 🐀",
        "Boi 🐂",
        "Tigre 🐅",
        "Coelho 🐇",
        "Dragão 🐉",
        "Serpente 🐍",
        "Cavalo 🐎",
        "Cabra 🐐",
    ]
    return animais[ano % 12]


def calcular_compatibilidade(s1: str, s2: str):
    e1 = INFO_SIGNOS[s1]["elemento"]
    e2 = INFO_SIGNOS[s2]["elemento"]

    if s1 == s2:
        return (
            92,
            "Espelho Cósmico! 🔥",
            (
                "Vocês pensam e sentem na mesma frequência! A conexão é"
                " instantânea, só cuidem para não teimarem ao mesmo tempo."
            ),
        )
    elif e1 == e2:
        return (
            95,
            "Sintonia de Elemento! ✨",
            (
                f"Ambos são do elemento {e1}! Vocês falam a mesma língua"
                " emocional e se entendem apenas pelo olhar."
            ),
        )
    elif {e1, e2} in [{"Fogo", "Ar"}, {"Terra", "Água"}]:
        return (
            89,
            "Combinação Explosiva! 🚀",
            (
                f"{e1} e {e2} se alimentam e se completam naturalmente. Um traz"
                " exatamente o que o outro precisa para crescer."
            ),
        )
    else:
        return (
            76,
            "Atração dos Opostos! ⚡",
            (
                f"{e1} e {e2} têm ritmos diferentes, o que gera muita"
                " curiosidade e aprendizado mútuo. Quando ajustam o passo, são"
                " imbatíveis!"
            ),
        )


@app.route("/", methods=["GET", "POST"])
def index():
    dados = None
    match_dados = None
    aba_ativa = "perfil"
    data_selecionada = ""
    data1 = ""
    data2 = ""
    lua_atual = calcular_fase_lua()

    if request.method == "POST":
        acao = request.form.get("acao")

        if acao == "perfil":
            aba_ativa = "perfil"
            data_selecionada = request.form.get("data")
            if data_selecionada:
                dt = datetime.strptime(data_selecionada, "%Y-%m-%d")
                nome_signo = calcular_signo(dt.day, dt.month)
                info = INFO_SIGNOS[nome_signo]
                cor_p, cor_s = CORES_ELEMENTO[info["elemento"]]

                semente = dt.day + dt.month + datetime.now().day
                random.seed(semente)
                numeros = sorted(random.sample(range(1, 61), 4))
                energia = random.randint(82, 100)
                frase = random.choice(FRASES_ORACULO)

                dados = {
                    "nome": nome_signo,
                    "emoji": info["emoji"],
                    "elemento": info["elemento"],
                    "planeta": info["planeta"],
                    "match": info["match"],
                    "descricao": info["descricao"],
                    "chines": calcular_signo_chines(dt.year),
                    "numeros": " - ".join(f"{n:02d}" for n in numeros),
                    "energia": energia,
                    "frase": frase,
                    "cor_primaria": cor_p,
                    "cor_secundaria": cor_s,
                }

        elif acao == "match":
            aba_ativa = "match"
            data1 = request.form.get("data1")
            data2 = request.form.get("data2")
            if data1 and data2:
                dt1 = datetime.strptime(data1, "%Y-%m-%d")
                dt2 = datetime.strptime(data2, "%Y-%m-%d")
                s1 = calcular_signo(dt1.day, dt1.month)
                s2 = calcular_signo(dt2.day, dt2.month)

                porcentagem, titulo, veredito = calcular_compatibilidade(s1, s2)
                match_dados = {
                    "s1_nome": s1,
                    "s1_emoji": INFO_SIGNOS[s1]["emoji"],
                    "s1_elem": INFO_SIGNOS[s1]["elemento"],
                    "s2_nome": s2,
                    "s2_emoji": INFO_SIGNOS[s2]["emoji"],
                    "s2_elem": INFO_SIGNOS[s2]["elemento"],
                    "porcentagem": porcentagem,
                    "titulo": titulo,
                    "veredito": veredito,
                }

    return render_template_string(
        HTML_TEMPLATE,
        dados=dados,
        match_dados=match_dados,
        aba_ativa=aba_ativa,
        data_selecionada=data_selecionada,
        data1=data1,
        data2=data2,
        lua_atual=lua_atual,
    )


def abrir_chrome():
    url = "http://127.0.0.1:5000"
    try:
        webbrowser.get("chrome").open(url)
    except webbrowser.Error:
        webbrowser.open(url)


if __name__ == "__main__":
    Timer(1, abrir_chrome).start()
    app.run(port=5000, debug=False)