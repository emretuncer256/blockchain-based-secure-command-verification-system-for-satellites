// Global state
let currentUser = null;

// DOM Elements
const loginScreen = document.getElementById('loginScreen');
const dashboardScreen = document.getElementById('dashboardScreen');
const loginForm = document.getElementById('loginForm');
const loginError = document.getElementById('loginError');
const logoutBtn = document.getElementById('logoutBtn');
const sendCommandBtn = document.getElementById('sendCommandBtn');
const commandInput = document.getElementById('commandInput');
const commandResult = document.getElementById('commandResult');
const refreshBlockchainBtn = document.getElementById('refreshBlockchainBtn');
const verifyBlockchainBtn = document.getElementById('verifyBlockchainBtn');
const blockchainContainer = document.getElementById('blockchainContainer');

// Quick command buttons
document.querySelectorAll('.quick-cmd').forEach(btn => {
    btn.addEventListener('click', () => {
        commandInput.value = btn.dataset.cmd;
    });
});

// Login
loginForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;
    
    try {
        const response = await fetch('/api/login', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ username, password })
        });
        
        const data = await response.json();
        
        if (data.success) {
            currentUser = data.user;
            document.getElementById('currentUser').textContent = currentUser;
            loginScreen.classList.remove('active');
            dashboardScreen.classList.add('active');
            loadDashboard();
            showToast('Login successful!', 'success');
        } else {
            loginError.textContent = data.message;
            loginError.classList.add('show');
        }
    } catch (error) {
        loginError.textContent = 'Connection error';
        loginError.classList.add('show');
    }
});

// Logout
logoutBtn.addEventListener('click', async () => {
    try {
        await fetch('/api/logout', { method: 'POST' });
        currentUser = null;
        dashboardScreen.classList.remove('active');
        loginScreen.classList.add('active');
        loginForm.reset();
        showToast('Logged out successfully', 'info');
    } catch (error) {
        console.error('Logout error:', error);
    }
});

// Send Command
sendCommandBtn.addEventListener('click', async () => {
    const command = commandInput.value.trim();
    
    if (!command) {
        showToast('Please enter a command', 'error');
        return;
    }
    
    sendCommandBtn.disabled = true;
    sendCommandBtn.textContent = '⏳ Sending...';
    
    try {
        const response = await fetch('/api/send_command', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ command })
        });
        
        const data = await response.json();
        
        if (data.success) {
            commandResult.className = 'result-box success show';
            commandResult.innerHTML = `
                <h3>✅ Command Executed Successfully</h3>
                <p><strong>Command:</strong> ${data.block.command}</p>
                <p><strong>Block Index:</strong> #${data.block.index}</p>
                <p><strong>Processing Time:</strong> ${data.processing_time} ms</p>
                <p><strong>Hash:</strong> <code>${data.block.hash.substring(0, 32)}...</code></p>
            `;
            commandInput.value = '';
            showToast('Command executed successfully!', 'success');
            
            // Refresh data
            loadBlockchain();
            loadStats();
            loadSatelliteStatus();
        } else {
            commandResult.className = 'result-box error show';
            commandResult.innerHTML = `
                <h3>❌ Command Failed</h3>
                <p>${data.message}</p>
            `;
            showToast('Command execution failed', 'error');
        }
    } catch (error) {
        commandResult.className = 'result-box error show';
        commandResult.innerHTML = `
            <h3>❌ Error</h3>
            <p>Connection error: ${error.message}</p>
        `;
        showToast('Connection error', 'error');
    } finally {
        sendCommandBtn.disabled = false;
        sendCommandBtn.textContent = '🚀 Send Command';
    }
});

// Load Blockchain
async function loadBlockchain() {
    try {
        const response = await fetch('/api/blockchain');
        const data = await response.json();
        
        if (data.success) {
            blockchainContainer.innerHTML = '';
            
            if (data.blocks.length === 0) {
                blockchainContainer.innerHTML = '<div class="loading">No blocks yet</div>';
                return;
            }
            
            // Reverse to show newest first
            data.blocks.reverse().forEach(block => {
                const blockEl = document.createElement('div');
                blockEl.className = 'block-item';
                blockEl.innerHTML = `
                    <div class="block-header">
                        <span class="block-index">Block #${block.index}</span>
                        <span class="block-time">${new Date(block.timestamp).toLocaleString()}</span>
                    </div>
                    <div class="block-command">📝 ${block.command}</div>
                    <div class="block-user">👤 ${block.user}</div>
                    <div class="block-hash">🔐 ${block.hash}</div>
                `;
                blockchainContainer.appendChild(blockEl);
            });
        }
    } catch (error) {
        blockchainContainer.innerHTML = '<div class="loading">Error loading blockchain</div>';
    }
}

// Refresh Blockchain
refreshBlockchainBtn.addEventListener('click', () => {
    loadBlockchain();
    showToast('Blockchain refreshed', 'info');
});

// Verify Blockchain
verifyBlockchainBtn.addEventListener('click', async () => {
    verifyBlockchainBtn.disabled = true;
    verifyBlockchainBtn.textContent = '⏳ Verifying...';
    
    try {
        const response = await fetch('/api/verify_blockchain', { method: 'POST' });
        const data = await response.json();
        
        if (data.success) {
            if (data.is_valid) {
                showToast(`✅ Blockchain is VALID (${data.total_blocks} blocks, ${data.verification_time}ms)`, 'success');
            } else {
                showToast('❌ Blockchain integrity compromised!', 'error');
            }
        }
    } catch (error) {
        showToast('Verification error', 'error');
    } finally {
        verifyBlockchainBtn.disabled = false;
        verifyBlockchainBtn.textContent = '🔍 Verify Blockchain Integrity';
    }
});

// Load Stats
async function loadStats() {
    try {
        const response = await fetch('/api/stats');
        const data = await response.json();
        
        if (data.success) {
            document.getElementById('totalBlocks').textContent = data.total_blocks;
            document.getElementById('blockchainStatus').textContent = data.blockchain_valid ? 'VALID' : 'INVALID';
            document.getElementById('satelliteStatus').textContent = data.satellite_status;
            document.getElementById('commandsExecuted').textContent = data.commands_executed;
        }
    } catch (error) {
        console.error('Stats error:', error);
    }
}

// Load Satellite Status
async function loadSatelliteStatus() {
    try {
        const response = await fetch('/api/satellite_status');
        const data = await response.json();
        
        if (data.success) {
            const satelliteInfo = document.getElementById('satelliteInfo');
            
            if (data.executed_commands === 0) {
                satelliteInfo.innerHTML = '<p>Waiting for commands...</p>';
            } else {
                let html = `<p><strong>Status:</strong> ${data.status}</p>`;
                html += `<p><strong>Total Commands Executed:</strong> ${data.executed_commands}</p>`;
                
                if (data.recent_commands.length > 0) {
                    html += '<p><strong>Recent Commands:</strong></p><ul>';
                    data.recent_commands.forEach(cmd => {
                        html += `<li>${cmd.command} (by ${cmd.user})</li>`;
                    });
                    html += '</ul>';
                }
                
                satelliteInfo.innerHTML = html;
            }
        }
    } catch (error) {
        console.error('Satellite status error:', error);
    }
}

// Load Dashboard
function loadDashboard() {
    loadBlockchain();
    loadStats();
    loadSatelliteStatus();
    
    // Auto-refresh every 5 seconds
    setInterval(() => {
        loadStats();
        loadSatelliteStatus();
    }, 5000);
}

// Toast Notification
function showToast(message, type = 'info') {
    const toast = document.getElementById('toast');
    toast.textContent = message;
    toast.className = `toast ${type} show`;
    
    setTimeout(() => {
        toast.classList.remove('show');
    }, 3000);
}

// Enter key to send command
commandInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        sendCommandBtn.click();
    }
});
