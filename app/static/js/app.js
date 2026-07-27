const resumeFile = document.getElementById("resumeFile");
const fileName = document.getElementById("fileName");
const jobDescription = document.getElementById("jobDescription");
const analyzeBtn = document.getElementById("analyzeBtn");

const atsScore = document.getElementById("atsScore");
const semanticScore = document.getElementById("semanticScore");
const tfidfScore = document.getElementById("tfidfScore");

const matchedSkills = document.getElementById("matchedSkills");
const missingSkills = document.getElementById("missingSkills");
const extraSkills = document.getElementById("extraSkills");

const aiReview = document.getElementById("aiReview");

const copyReviewBtn = document.getElementById("copyReviewBtn");

const downloadPdfBtn =
document.getElementById("downloadPdfBtn");

function renderSkills(container, skills, type) {

    container.innerHTML = "";

    if (!skills || skills.length === 0) {

        container.innerHTML = "<p>None</p>";

        return;

    }

    skills.forEach(skill => {

        const chip = document.createElement("span");

        chip.className = `skill-chip ${type}`;

        chip.textContent = skill;

        container.appendChild(chip);

    });

}

    resumeFile.addEventListener("change", () => {

    if (resumeFile.files.length) {

        fileName.textContent =
            "Selected: " + resumeFile.files[0].name;

    }
});

function animateGauge(circleId, valueId, score) {

    const circle = document.getElementById(circleId);
    const value = document.getElementById(valueId);

    const radius = 70;
    const circumference = 2 * Math.PI * radius;

    circle.style.strokeDasharray = circumference;
    circle.style.strokeDashoffset = circumference;

    let color = "#ef4444"; // Red

    if (score >= 90) {
        color = "#22c55e"; // Green
    } else if (score >= 75) {
        color = "#f59e0b"; // Orange
    }

    circle.style.stroke = color;

    let current = 0;

    const animation = setInterval(() => {

        if (current >= score) {

            clearInterval(animation);

        } else {

            current++;

            value.textContent = current + "%";

            const offset =
                circumference - (current / 100) * circumference;

            circle.style.strokeDashoffset = offset;

        }

    }, 15);

}
analyzeBtn.addEventListener("click", async () => {

    if (!resumeFile.files.length) {
        alert("Please upload a resume.");
        return;
    }

    if (!jobDescription.value.trim()) {
        alert("Please enter a job description.");
        return;
    }

    analyzeBtn.disabled = true;

    document.getElementById("buttonText").textContent =
    "Analyzing...";

    try {

        // STEP 1 - Parse Resume

        const formData = new FormData();
        formData.append("file", resumeFile.files[0]);

        const parseResponse = await fetch("/analyze/parse", {
            method: "POST",
            body: formData
        });

        if (!parseResponse.ok) {
            throw new Error("Resume parsing failed.");
        }

        const parsed = await parseResponse.json();

        // STEP 2 - Match Resume

        const matchResponse = await fetch("/analyze/match", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({

                resume_text: parsed.raw_text,

                job_description: jobDescription.value

            })

        });

        if (!matchResponse.ok) {
            throw new Error("Analysis failed.");
        }

        const result = await matchResponse.json();

        animateGauge(
            "atsCircle",
            "atsScore",
            Math.round(result.ats_score)
        );

        animateGauge(
            "semanticCircle",
            "semanticScore",
            Math.round(result.semantic_similarity)
        );

        animateGauge(
            "tfidfCircle",
            "tfidfScore",
            Math.round(result.tfidf_similarity)
        );

        renderSkills(
            matchedSkills,
            result.matched_skills,
            "skill-match"
        );

        renderSkills(
            missingSkills,
            result.missing_skills,
            "skill-missing"
        );

        renderSkills(
            extraSkills,
            result.extra_skills,
            "skill-extra"
        );

        aiReview.textContent =
            result.ai_review;

    }

    catch (error) {

        console.error(error);

        alert(error.message);

    }

    finally {

        analyzeBtn.disabled = false;

        document.getElementById("buttonText").textContent =
        "Analyze Resume";

    }

});

const themeToggle = document.getElementById("themeToggle");

const savedTheme = localStorage.getItem("theme");

if(savedTheme==="dark"){

    document.body.classList.add("dark");

    themeToggle.textContent="☀️";

}

themeToggle.addEventListener("click",()=>{

    document.body.classList.toggle("dark");

    if(document.body.classList.contains("dark")){

        localStorage.setItem("theme","dark");

        themeToggle.textContent="☀️";

    }else{

        localStorage.setItem("theme","light");

        themeToggle.textContent="🌙";

    }

});

copyReviewBtn.addEventListener("click", async () => {

    const review = aiReview.textContent.trim();

    if (!review) {

        alert("No review available to copy.");

        return;

    }

    try {

        await navigator.clipboard.writeText(review);

        copyReviewBtn.textContent = "✓ Copied";

        copyReviewBtn.classList.add("copied");

        setTimeout(() => {

            copyReviewBtn.textContent = "📋 Copy";

            copyReviewBtn.classList.remove("copied");

        }, 2000);

    } catch (err) {

        alert("Copy failed.");

    }

});

downloadPdfBtn.addEventListener("click", () => {

    if (!aiReview.textContent.trim()) {

        alert("Please analyze a resume first.");

        return;

    }

    const { jsPDF } = window.jspdf;

    const doc = new jsPDF();

    let y = 20;

    doc.setFontSize(20);
    doc.text("AI Resume Analysis Report", 20, y);

    y += 15;

    doc.setFontSize(12);

    doc.text(`ATS Score: ${atsScore.textContent}`,20,y);
    y += 10;

    doc.text(`Semantic Match: ${semanticScore.textContent}`,20,y);
    y += 10;

    doc.text(`TF-IDF Match: ${tfidfScore.textContent}`,20,y);
    y += 15;

    doc.text("Matched Skills:",20,y);
    y += 8;

    doc.text(
        matchedSkills.innerText || "None",
        25,
        y
    );

    y += 15;

    doc.text("Missing Skills:",20,y);
    y += 8;

    doc.text(
        missingSkills.innerText || "None",
        25,
        y
    );

    y += 15;

    doc.text("Extra Skills:",20,y);
    y += 8;

    doc.text(
        extraSkills.innerText || "None",
        25,
        y
    );

    y += 15;

    doc.text("AI Resume Review:",20,y);
    y += 8;

    const review =
        doc.splitTextToSize(
            aiReview.textContent,
            170
        );

    doc.text(review,20,y);

    y += review.length * 7 + 15;

    doc.text(
        "Generated: " +
        new Date().toLocaleString(),
        20,
        y
    );

    doc.save("AI_Resume_Report.pdf");

});