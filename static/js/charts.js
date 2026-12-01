
// Dashboard subject performance chart
if (window.dashboardData) {

    const data = window.dashboardData;

    const subjectCanvas = document.getElementById("subjectChart");

    if (subjectCanvas) {

        new Chart(subjectCanvas, {
            type: "bar",

            data: {
                labels: data.subjects,

                datasets: [{
                    label: "Average Marks",
                    data: data.averages,
                    backgroundColor: "#3975bd",
                    borderRadius: 5
                }]
            },

            options: {
                responsive: true,

                scales: {
                    y: {
                        beginAtZero: true,
                        max: 100
                    }
                }
            }
        });

    }


    // Dashboard grade distribution chart
    const gradeCanvas = document.getElementById("gradeChart");

    if (gradeCanvas) {

        new Chart(gradeCanvas, {
            type: "doughnut",

            data: {
                labels: data.grades,

                datasets: [{
                    label: "Number of Students",
                    data: data.grade_counts,
                    backgroundColor: [
                        "#2457a7",
                        "#3684c5",
                        "#36a58a",
                        "#e2b64b",
                        "#e58b48",
                        "#d65b5b"
                    ]
                }]
            },

            options: {
                responsive: true
            }
        });

    }

}


// Performance analysis chart
if (window.analysisData) {

    const data = window.analysisData;

    const analysisCanvas = document.getElementById("analysisChart");

    if (analysisCanvas) {

        new Chart(analysisCanvas, {
            type: "bar",

            data: {
                labels: data.subjects,

                datasets: [{
                    label: "Average Marks",
                    data: data.averages,
                    backgroundColor: "#36a58a",
                    borderRadius: 5
                }]
            },

            options: {
                responsive: true,

                scales: {
                    y: {
                        beginAtZero: true,
                        max: 100
                    }
                }
            }
        });

    }

}
