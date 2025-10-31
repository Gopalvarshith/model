// Handle form submission
document.getElementById('prediction-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    // Get all feature values
    const features = [];
    const inputs = document.querySelectorAll('.feature-input input');
    inputs.forEach(input => {
        features.push(parseFloat(input.value));
    });
    
    // Get selected model
    const model = document.getElementById('model-select').value;
    
    // Show loading, hide result
    document.getElementById('loading').classList.remove('hidden');
    document.getElementById('result').classList.add('hidden');
    
    try {
        const response = await fetch('/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                features: features,
                model: model
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            displayResult(data);
        } else {
            alert('Error: ' + data.error);
        }
    } catch (error) {
        alert('Error making prediction: ' + error.message);
    } finally {
        document.getElementById('loading').classList.add('hidden');
    }
});

// Display prediction result
function displayResult(data) {
    const resultDiv = document.getElementById('result');
    const resultContent = document.getElementById('result-content');
    
    const diagnosisClass = data.prediction === 1 ? 'positive' : 'negative';
    
    let html = `
        <div class="diagnosis ${diagnosisClass}">
            ${data.diagnosis}
        </div>
        <div class="result-item">
            <strong>Model Used:</strong> ${data.model_used}
        </div>
    `;
    
    if (data.probability !== null) {
        const percentage = (data.probability * 100).toFixed(1);
        const confidenceLevel = percentage > 90 ? 'Very High' : 
                               percentage > 75 ? 'High' : 
                               percentage > 60 ? 'Moderate' : 'Low';
        const barColor = percentage > 90 ? '#d32f2f' : 
                        percentage > 75 ? '#f57c00' : 
                        percentage > 60 ? '#fbc02d' : '#388e3c';
        
        html += `
            <div class="result-item">
                <strong>Confidence Level:</strong> ${confidenceLevel}
                <div class="probability-bar">
                    <div class="probability-fill" style="width: ${percentage}%; background: ${barColor}">
                        ${percentage}%
                    </div>
                </div>
                <p style="font-size: 0.9em; color: #666; margin-top: 10px;">
                    ${percentage < 70 ? '⚠️ Lower confidence - consider additional testing' : 
                      percentage < 85 ? 'ℹ️ Moderate confidence - results should be verified' : 
                      '✓ High confidence prediction'}
                </p>
            </div>
        `;
    }
    
    resultContent.innerHTML = html;
    resultDiv.classList.remove('hidden');
    
    // Scroll to result
    resultDiv.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

// Load sample data
async function loadSampleData(type) {
    try {
        const response = await fetch('/sample_data');
        const data = await response.json();
        
        const sampleData = type === 'healthy' ? data.healthy : data.parkinsons;
        const inputs = document.querySelectorAll('.feature-input input');
        
        inputs.forEach((input, index) => {
            input.value = sampleData[index];
        });
        
        // Show notification
        const notification = document.createElement('div');
        notification.textContent = `Loaded ${type} sample data`;
        notification.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            background: #4caf50;
            color: white;
            padding: 15px 25px;
            border-radius: 8px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.3);
            z-index: 1000;
        `;
        document.body.appendChild(notification);
        
        setTimeout(() => {
            notification.remove();
        }, 2000);
        
    } catch (error) {
        alert('Error loading sample data: ' + error.message);
    }
}

// Clear form
function clearForm() {
    document.getElementById('prediction-form').reset();
    document.getElementById('result').classList.add('hidden');
}

// Compare all models
async function compareAllModels() {
    // Get all feature values
    const features = [];
    const inputs = document.querySelectorAll('.feature-input input');
    
    // Check if form is filled
    let allFilled = true;
    inputs.forEach(input => {
        if (!input.value) {
            allFilled = false;
        }
        features.push(parseFloat(input.value) || 0);
    });
    
    if (!allFilled) {
        alert('Please fill all fields or load sample data first');
        return;
    }
    
    // Show loading
    document.getElementById('loading').classList.remove('hidden');
    document.getElementById('result').classList.add('hidden');
    
    try {
        // Get available models
        const modelsResponse = await fetch('/models');
        const modelsData = await modelsResponse.json();
        const models = modelsData.models;
        
        // Make predictions with all models
        const predictions = [];
        for (const model of models) {
            const response = await fetch('/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    features: features,
                    model: model
                })
            });
            
            const data = await response.json();
            if (response.ok) {
                predictions.push({
                    model: model,
                    ...data
                });
            }
        }
        
        // Display comparison results
        displayComparison(predictions);
        
    } catch (error) {
        alert('Error comparing models: ' + error.message);
    } finally {
        document.getElementById('loading').classList.add('hidden');
    }
}

// Display comparison results
function displayComparison(predictions) {
    const resultDiv = document.getElementById('result');
    const resultContent = document.getElementById('result-content');
    
    // Sort by confidence
    predictions.sort((a, b) => b.probability - a.probability);
    
    let html = '<h3 style="margin-bottom: 20px;">Model Comparison Results</h3>';
    
    // Summary
    const positiveCount = predictions.filter(p => p.prediction === 1).length;
    const avgConfidence = (predictions.reduce((sum, p) => sum + p.probability, 0) / predictions.length * 100).toFixed(1);
    
    html += `
        <div class="comparison-summary">
            <p><strong>Models predicting Parkinson's:</strong> ${positiveCount} out of ${predictions.length}</p>
            <p><strong>Average confidence:</strong> ${avgConfidence}%</p>
        </div>
    `;
    
    // Individual results
    html += '<div class="comparison-grid">';
    predictions.forEach(pred => {
        const diagnosisClass = pred.prediction === 1 ? 'positive' : 'negative';
        const percentage = (pred.probability * 100).toFixed(1);
        const barColor = pred.prediction === 1 ? '#d32f2f' : '#388e3c';
        
        html += `
            <div class="comparison-card ${diagnosisClass}">
                <h4>${pred.model}</h4>
                <div class="diagnosis-badge ${diagnosisClass}">
                    ${pred.diagnosis}
                </div>
                <div class="probability-bar" style="margin-top: 10px;">
                    <div class="probability-fill" style="width: ${percentage}%; background: ${barColor}">
                        ${percentage}%
                    </div>
                </div>
            </div>
        `;
    });
    html += '</div>';
    
    resultContent.innerHTML = html;
    resultDiv.classList.remove('hidden');
    resultDiv.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

// Add input validation
document.querySelectorAll('.feature-input input').forEach(input => {
    input.addEventListener('input', function() {
        if (this.value && isNaN(this.value)) {
            this.style.borderColor = '#d32f2f';
        } else {
            this.style.borderColor = '#ddd';
        }
    });
});
