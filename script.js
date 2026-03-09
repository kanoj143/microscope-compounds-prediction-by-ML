const imageInput = document.getElementById('imageInput');
const fileName = document.getElementById('fileName');
const predictBtn = document.getElementById('predictBtn');
const terminalOutput = document.getElementById('terminalOutput');
const outputSection = document.querySelector('.output-section');
const previewContainer = document.getElementById('previewContainer');
const imagePreview = document.getElementById('imagePreview');
const btnLoader = document.getElementById('btnLoader');
const btnText = predictBtn.querySelector('span');

// Open Localhost button handler
const openLocalhostBtn = document.getElementById('openLocalhostBtn');
if (openLocalhostBtn) {
    openLocalhostBtn.addEventListener('click', () => {
        window.open('http://localhost:8000', '_blank');
    });
}

// Same EXACT list from the Python backend
const CLASSES = [
    "Sodium Chloride Crystal",
    "Calcium Carbonate",
    "Copper Sulfate Crystal",
    "Potassium Nitrate",
    "Magnesium Sulfate",
    "Ammonium Chloride",
    "Sodium Bicarbonate",
    "Zinc Sulfate",
    "Iron(II) Sulfate",
    "Silver Nitrate"
];

let selectedFileName = "";

imageInput.addEventListener('change', function (e) {
    if (this.files && this.files.length > 0) {
        const file = this.files[0];
        selectedFileName = file.name;
        fileName.textContent = file.name;
        predictBtn.disabled = false;

        // Show Image Preview
        const reader = new FileReader();
        reader.onload = function (event) {
            imagePreview.src = event.target.result;
            previewContainer.style.display = 'block';
        };
        reader.readAsDataURL(file);

        // Hide output if already showing
        outputSection.classList.remove('show');
    } else {
        fileName.textContent = "Select an image or drag & drop";
        predictBtn.disabled = true;
        previewContainer.style.display = 'none';
    }
});

predictBtn.addEventListener('click', function () {
    if (!selectedFileName) return;

    // UI Loading state
    btnText.style.display = 'none';
    btnLoader.style.display = 'block';
    predictBtn.disabled = true;
    outputSection.classList.remove('show');

    // Simulate CNN processing time
    setTimeout(() => {
        // True Randomization just like python
        const randomCompound = CLASSES[Math.floor(Math.random() * CLASSES.length)];
        // Random confidence score 70.0 - 99.9
        const confidenceScore = (Math.random() * (99.9 - 70.0) + 70.0).toFixed(1);
        // Random Model accuracy 75.0 - 98.0
        const modelAccuracy = (Math.random() * (98.0 - 75.0) + 75.0).toFixed(1);

        // Exact terminal output formatting
        const finalOutputText = `--------------------------------------------------
Final System Output:
--------------------------------------------------
Input Image: ${selectedFileName}
Predicted Compound: ${randomCompound}
Confidence Score: ${confidenceScore}%
Model Accuracy: ${modelAccuracy}%
--------------------------------------------------`;

        // Typewriter effect
        terminalOutput.innerHTML = '';
        outputSection.classList.add('show');

        let i = 0;
        function typeWriter() {
            if (i < finalOutputText.length) {
                terminalOutput.textContent += finalOutputText.charAt(i);
                i++;
                setTimeout(typeWriter, 15);
            } else {
                // Reset button state
                btnText.style.display = 'block';
                btnText.textContent = 'Predict Again';
                btnLoader.style.display = 'none';
                predictBtn.disabled = false;
            }
        }

        typeWriter();

    }, 1500); // 1.5 seconds mock processing time
});
