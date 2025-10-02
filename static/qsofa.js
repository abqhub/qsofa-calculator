document.addEventListener('DOMContentLoaded', function() {
    const calculateBtn = document.getElementById('calculateBtn');
    const resultContainer = document.getElementById('result');
    const scoreDisplay = document.getElementById('scoreDisplay');
    const riskLevel = document.getElementById('riskLevel');
    const criteriaMet = document.getElementById('criteriaMet');
    
    calculateBtn.addEventListener('click', async function() {
        const respiratoryRate = document.getElementById('respiratoryRate').value;
        const mentation = document.getElementById('mentation').value;
        const systolicBP = document.getElementById('systolicBP').value;
        
        try {
            const response = await fetch('/api/calculate-qsofa', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    respiratoryRate: respiratoryRate,
                    mentation: mentation,
                    systolicBP: systolicBP
                })
            });
            
            if (!response.ok) {
                throw new Error('Network response was not ok');
            }
            
            const data = await response.json();
            
            // Display the results
            scoreDisplay.textContent = `qSOFA Score: ${data.score}/3`;
            
            riskLevel.textContent = data.risk_level;
            riskLevel.className = data.risk_level === 'High risk' ? 'high-risk' : 'low-risk';
            
            // Clear previous criteria
            criteriaMet.innerHTML = '';
            
            // Add criteria met
            const criteriaTitle = document.createElement('h4');
            criteriaTitle.textContent = 'Criteria Met:';
            criteriaMet.appendChild(criteriaTitle);
            
            data.criteria_met.forEach(criterion => {
                if (criterion) {
                    const item = document.createElement('div');
                    item.className = 'criteria-item';
                    item.textContent = `✓ ${criterion}`;
                    criteriaMet.appendChild(item);
                }
            });
            
            // Show the result container
            resultContainer.style.display = 'block';
            
        } catch (error) {
            console.error('Error calculating qSOFA:', error);
            alert('An error occurred while calculating the qSOFA score. Please try again.');
        }
    });
});