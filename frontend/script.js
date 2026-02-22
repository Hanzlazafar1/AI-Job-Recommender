document.addEventListener('DOMContentLoaded', () => {
    const dropZone = document.getElementById('drop-zone');
    const resumeInput = document.getElementById('resume-input');
    const analyzeBtn = document.getElementById('analyze-btn');
    const fileInfo = document.getElementById('file-info');
    const filenameDisplay = document.getElementById('filename');
    const cancelFileBtn = document.getElementById('cancel-file');
    const loader = document.getElementById('loader');
    const resultsSection = document.getElementById('results');

    let selectedFile = null;

    // Handle Drop Zone Click
    dropZone.addEventListener('click', () => resumeInput.click());

    // Handle File Selection
    resumeInput.addEventListener('change', (e) => {
        handleFile(e.target.files[0]);
    });

    // Drag & Drop
    dropZone.addEventListener('dragover', (e) => {
        e.preventDefault();
        dropZone.classList.add('drag-over');
    });

    dropZone.addEventListener('dragleave', () => {
        dropZone.classList.remove('drag-over');
    });

    dropZone.addEventListener('drop', (e) => {
        e.preventDefault();
        dropZone.classList.remove('drag-over');
        handleFile(e.dataTransfer.files[0]);
    });

    function handleFile(file) {
        if (file && file.type === 'application/pdf') {
            selectedFile = file;
            filenameDisplay.textContent = file.name;
            fileInfo.classList.remove('hidden');
            dropZone.classList.add('hidden');
            analyzeBtn.disabled = false;
            analyzeBtn.classList.remove('btn-disabled');
        } else {
            alert('Please upload a valid PDF file.');
        }
    }

    cancelFileBtn.addEventListener('click', (e) => {
        e.stopPropagation();
        selectedFile = null;
        fileInfo.classList.add('hidden');
        dropZone.classList.remove('hidden');
        analyzeBtn.disabled = true;
        analyzeBtn.classList.add('btn-disabled');
        resumeInput.value = '';
    });

    // Handle Analysis
    analyzeBtn.addEventListener('click', async () => {
        if (!selectedFile) return;

        const formData = new FormData();
        formData.append('file', selectedFile);

        loader.classList.remove('hidden');
        resultsSection.classList.add('hidden');

        try {
            const response = await fetch('/api/analyze', {
                method: 'POST',
                body: formData
            });

            if (!response.ok) {
                const error = await response.json();
                throw new Error(error.detail || 'Analysis failed');
            }

            const data = await response.json();
            displayResults(data);

            // Scroll to results
            resultsSection.scrollIntoView({ behavior: 'smooth' });
        } catch (error) {
            console.error('Error:', error);
            alert('Error analyzing resume: ' + error.message);
        } finally {
            loader.classList.add('hidden');
        }
    });

    function displayResults(data) {
        resultsSection.classList.remove('hidden');

        // Analysis Cards
        document.getElementById('summary-content').innerHTML = marked.parse(data.analysis.summary);
        document.getElementById('skills-content').innerHTML = marked.parse(data.analysis.skills);
        document.getElementById('roadmap-content').innerHTML = marked.parse(data.analysis.roadmap);

        // Jobs
        document.getElementById('search-query-display').textContent = data.jobs.search_query;

        const linkedinList = document.getElementById('linkedin-jobs');
        const indeedList = document.getElementById('indeed-jobs');

        linkedinList.innerHTML = (data.jobs.linkedin && data.jobs.linkedin.length)
            ? data.jobs.linkedin.map(job => createJobItem(job, 'LinkedIn')).join('')
            : '<p class="text-muted">No jobs found on LinkedIn.</p>';

        indeedList.innerHTML = (data.jobs.indeed && data.jobs.indeed.length)
            ? data.jobs.indeed.map(job => createJobItem(job, 'Indeed')).join('')
            : '<p class="text-muted">No jobs found on Indeed.</p>';
    }

    function createJobItem(job, source) {
        const title = job.title || job.jobTitle || 'Career Opportunity';
        const company = job.companyName || job.company || 'Confidential Company';
        const location = job.location || 'Pakistan';
        const url = job.jobUrl || job.url || '#';

        return `
            <div class="job-item">
                <span class="job-badge">${source}</span>
                <a href="${url}" target="_blank">${title}</a>
                <div class="job-meta">
                    <span class="job-company">${company}</span>
                    <span class="job-location"><i class="fas fa-map-marker-alt"></i> ${location}</span>
                </div>
            </div>
        `;
    }
});
