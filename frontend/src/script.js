// DOM elements

const clock = document.getElementById("clock");
const themeToggle = document.getElementById("theme-toggle");
const runButton = document.getElementById("run-pipeline");
const clearButton = document.getElementById("clear-terminal");
const terminal = document.getElementById("terminal");
const progressBar = document.getElementById("progress-bar");
const pipelineStatus = document.getElementById("pipeline-status");

const stages = document.querySelectorAll(".stage");

let pipelineRunning = false;


// Live clock

function updateClock() {
    clock.textContent = new Date().toLocaleTimeString("nl-NL");
}

updateClock();
setInterval(updateClock, 1000);


// Dark mode and light mode

function applyTheme(theme) {
    const isLight = theme === "light";

    document.body.classList.toggle("light-mode", isLight);

    themeToggle.textContent = isLight ? "☾" : "☀";

    themeToggle.setAttribute(
        "aria-label",
        isLight ? "Dark mode inschakelen" : "Light mode inschakelen"
    );
}

let savedTheme = "dark";

try {
    savedTheme = localStorage.getItem("devops-theme") || "dark";
} catch {
    // The website also works without localStorage.
}

applyTheme(savedTheme);

themeToggle.addEventListener("click", () => {
    const isLight = document.body.classList.contains("light-mode");
    const newTheme = isLight ? "dark" : "light";

    applyTheme(newTheme);

    try {
        localStorage.setItem("devops-theme", newTheme);
    } catch {
        // Theme storage is optional.
    }
});


// Terminal logging

function addLog(message, level = "INFO") {
    const timestamp = new Date().toLocaleTimeString("nl-NL");

    terminal.textContent +=
        `[${timestamp}] [${level}] ${message}\n`;

    terminal.scrollTop = terminal.scrollHeight;
}

function initializeTerminal() {
    terminal.textContent = "$ devops --initialize\n\n";

    addLog("DevOps dashboard initialized.");
    addLog("Environment: development");
    addLog("Branch: dev");
    addLog("Platform: GitHub Pages");
    addLog("Pipeline simulation ready.");
}

initializeTerminal();

clearButton.addEventListener("click", () => {
    terminal.textContent = "";
    addLog("Terminal cleared.");
});


// Utility function

function sleep(milliseconds) {
    return new Promise(resolve => {
        setTimeout(resolve, milliseconds);
    });
}


// Pipeline simulation

const pipelineSteps = [
    {
        id: "stage-code",
        name: "Code",
        duration: 1000,
        messages: [
            "Connecting to GitHub repository...",
            "Checking out dev branch...",
            "Source code retrieved."
        ]
    },
    {
        id: "stage-build",
        name: "Build",
        duration: 1800,
        messages: [
            "Installing Python dependencies...",
            "Building frontend container...",
            "Building backend container...",
            "Container images built."
        ]
    },
    {
        id: "stage-test",
        name: "Test",
        duration: 1500,
        messages: [
            "Running simulated unit tests...",
            "Running simulated integration tests...",
            "Running simulated acceptance tests...",
            "All simulated tests passed."
        ]
    },
    {
        id: "stage-deploy",
        name: "Deploy",
        duration: 2000,
        messages: [
            "Connecting to simulated Kubernetes cluster...",
            "Updating frontend deployment...",
            "Updating backend deployment...",
            "Simulated health check passed."
        ]
    }
];


// Reset pipeline

function resetPipeline() {
    stages.forEach(stage => {
        stage.classList.remove("running", "success");
        stage.querySelector("small").textContent = "Pending";
    });

    progressBar.style.width = "0%";
    pipelineStatus.textContent = "Ready";
    pipelineStatus.style.color = "";
}


// Execute pipeline

async function runPipeline() {
    if (pipelineRunning) {
        return;
    }

    pipelineRunning = true;
    runButton.disabled = true;
    runButton.textContent = "Running pipeline...";

    resetPipeline();

    terminal.textContent = "$ pipeline --simulate\n\n";

    addLog("Starting CI/CD pipeline simulation.");
    addLog("No real infrastructure will be modified.");

    const startTime = performance.now();

    for (let i = 0; i < pipelineSteps.length; i++) {
        const step = pipelineSteps[i];
        const element = document.getElementById(step.id);

        element.classList.add("running");
        element.querySelector("small").textContent = "Running";

        pipelineStatus.textContent = `${step.name} in progress...`;

        addLog(`Starting ${step.name} stage.`);

        for (const message of step.messages) {
            await sleep(step.duration / step.messages.length);
            addLog(message);
        }

        element.classList.remove("running");
        element.classList.add("success");
        element.querySelector("small").textContent = "Success";

        const progress = ((i + 1) / pipelineSteps.length) * 100;

        progressBar.style.width = `${progress}%`;

        addLog(`${step.name} completed.`, "OK");
    }

    const elapsedTime = (
        (performance.now() - startTime) / 1000
    ).toFixed(2);

    addLog("------------------------------");
    addLog("All pipeline stages completed.", "SUCCESS");
    addLog(`Execution time: ${elapsedTime}s`);
    addLog("Simulation finished successfully.", "SUCCESS");

    pipelineStatus.textContent = "✓ Pipeline successful";
    pipelineStatus.style.color = "#22c55e";

    runButton.textContent = "↻ Run again";
    runButton.disabled = false;
    pipelineRunning = false;
}


// Event listener

runButton.addEventListener("click", runPipeline);
