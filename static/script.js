// ===== NAVBAR SCROLL EFFECT =====
const navbar = document.getElementById('navbar');
if (navbar) {
    window.addEventListener('scroll', () => {
        navbar.classList.toggle('scrolled', window.scrollY > 30);
    });
}

// ===== HAMBURGER MENU =====
const hamburger = document.getElementById('hamburger');
const mobileMenu = document.getElementById('mobile-menu');
if (hamburger) {
    hamburger.addEventListener('click', () => {
        mobileMenu.classList.toggle('open');
    });
}

// ===== REVEAL ON SCROLL =====
const reveals = document.querySelectorAll('.reveal');
const observer = new IntersectionObserver((entries) => {
    entries.forEach(e => { if (e.isIntersecting) e.target.classList.add('visible'); });
}, { threshold: 0.1 });
reveals.forEach(el => observer.observe(el));

// ===== HERO CANVAS ANIMATION =====
const heroCanvas = document.getElementById('hero-canvas');
if (heroCanvas) {
    const ctx = heroCanvas.getContext('2d');
    let particles = [];
    const resize = () => { heroCanvas.width = heroCanvas.offsetWidth; heroCanvas.height = heroCanvas.offsetHeight; };
    resize(); window.addEventListener('resize', resize);
    for (let i = 0; i < 60; i++) {
        particles.push({
            x: Math.random() * heroCanvas.width, y: Math.random() * heroCanvas.height,
            vx: (Math.random() - 0.5) * 0.4, vy: (Math.random() - 0.5) * 0.4,
            r: Math.random() * 2 + 0.5
        });
    }
    function drawParticles() {
        ctx.clearRect(0, 0, heroCanvas.width, heroCanvas.height);
        particles.forEach(p => {
            p.x += p.vx; p.y += p.vy;
            if (p.x < 0 || p.x > heroCanvas.width) p.vx *= -1;
            if (p.y < 0 || p.y > heroCanvas.height) p.vy *= -1;
            ctx.beginPath();
            ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
            ctx.fillStyle = 'rgba(0,200,255,0.6)';
            ctx.fill();
        });
        // Draw connecting lines
        particles.forEach((a, i) => {
            particles.slice(i + 1).forEach(b => {
                const d = Math.hypot(a.x - b.x, a.y - b.y);
                if (d < 120) {
                    ctx.beginPath();
                    ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y);
                    ctx.strokeStyle = `rgba(0,200,255,${0.15 * (1 - d / 120)})`;
                    ctx.lineWidth = 0.5; ctx.stroke();
                }
            });
        });
        requestAnimationFrame(drawParticles);
    }
    drawParticles();
}

// ===== CALCULATOR =====
async function calculatePotential() {
    const city = document.getElementById('city')?.value;
    const area = document.getElementById('area')?.value;
    const surface = document.getElementById('surface')?.value;
    const resultBox = document.getElementById('result-area');
    const potentialVal = document.getElementById('potential-val');
    const recText = document.getElementById('recommendation-text');

    if (!area || area <= 0) { alert("Please enter a valid area."); return; }

    const btn = document.querySelector('[onclick="calculatePotential()"]');
    if (btn) { btn.textContent = "Calculating..."; btn.disabled = true; }

    try {
        const res = await fetch('/api/calculate', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ city, area, surface })
        });
        const data = await res.json();
        potentialVal.textContent = data.annual_potential || '—';
        recText.textContent = data.recommendation || '—';
        resultBox.style.display = 'block';
    } catch (e) {
        potentialVal.textContent = "Error";
        recText.textContent = "Could not connect to server.";
        resultBox.style.display = 'block';
    } finally {
        if (btn) { btn.textContent = "Calculate Potential →"; btn.disabled = false; }
    }
}

// ===== AI CHAT =====
async function askAI() {
    const input = document.getElementById('chat-input');
    const container = document.getElementById('chat-messages');
    const question = input.value.trim();
    if (!question) return;

    appendMsg(container, question, 'user-message');
    input.value = '';

    const loadingDiv = appendMsg(container, '⏳ IBM Granite is thinking...', 'ai-message');
    container.scrollTop = container.scrollHeight;

    try {
        const res = await fetch('/api/ask', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ question })
        });
        const data = await res.json();
        loadingDiv.innerHTML = `🤖 <strong>IBM Granite AI:</strong> ${data.answer}`;
    } catch (e) {
        loadingDiv.textContent = "❌ Could not reach the AI Advisor.";
    }
    container.scrollTop = container.scrollHeight;
}

function quickAsk(text) {
    const input = document.getElementById('chat-input');
    if (input) { input.value = text; askAI(); }
}

function appendMsg(container, text, cls) {
    const d = document.createElement('div');
    d.className = `message ${cls}`;
    d.textContent = text;
    container.appendChild(d);
    return d;
}

// ===== ENTER KEY FOR CHAT =====
const chatInput = document.getElementById('chat-input');
if (chatInput) chatInput.addEventListener('keypress', e => { if (e.key === 'Enter') askAI(); });
