// Wait for the DOM to fully load
document.addEventListener("DOMContentLoaded", function () {
  // 1. Radar Chart – Concept Mastery Overview
  const ctxRadar = document.getElementById("radarChart").getContext("2d");
  new Chart(ctxRadar, {
    type: "radar",
    data: {
      labels: ["Python", "SQL", "Excel", "DevOps/Azure", "Problem Explanation"],
      datasets: [{
        label: "Concept Mastery Score",
        data: [8, 7, 9, 8, 6],
        backgroundColor: "rgba(54, 162, 235, 0.2)",
        borderColor: "rgba(54, 162, 235, 1)",
        borderWidth: 2,
        pointBackgroundColor: "rgba(54, 162, 235, 1)"
      }]
    },
    options: {
      responsive: true,
      plugins: {
        title: {
          display: true,
          text: "Concept Mastery Overview"
        }
      },
      scales: {
        r: {
          suggestedMin: 0,
          suggestedMax: 10,
          ticks: {
            stepSize: 1
          }
        }
      }
    }
  });

  // 2. Bar Chart – Strength vs Improvement Areas
  const ctxBar = document.getElementById("barChart").getContext("2d");
  new Chart(ctxBar, {
    type: "bar",
    data: {
      labels: ["Syntax Knowledge", "Real-world Mapping", "Explanation Skill", "Confidence Level"],
      datasets: [
        {
          label: "Strength",
          data: [1, 0, 0, 1],
          backgroundColor: "rgba(75, 192, 192, 0.6)",
          stack: "Stack 0"
        },
        {
          label: "Needs Practice",
          data: [0, 1, 1, 0],
          backgroundColor: "rgba(255, 99, 132, 0.6)",
          stack: "Stack 0"
        }
      ]
    },
    options: {
      responsive: true,
      plugins: {
        title: {
          display: true,
          text: "Strength vs Improvement Areas"
        },
        tooltip: {
          mode: "index",
          intersect: false
        }
      },
      scales: {
        x: {
          stacked: true
        },
        y: {
          stacked: true,
          beginAtZero: true,
          ticks: {
            stepSize: 1,
            precision: 0
          }
        }
      }
    }
  });

  // 3. Pie Chart – Answer Accuracy Ratio
  const ctxPie = document.getElementById("pieChart").getContext("2d");
  new Chart(ctxPie, {
    type: "pie",
    data: {
      labels: ["Correct Answers", "Partially Correct", "Needs Improvement"],
      datasets: [{
        data: [70, 25, 5],
        backgroundColor: [
          "rgba(75, 192, 192, 0.6)",
          "rgba(255, 206, 86, 0.6)",
          "rgba(255, 99, 132, 0.6)"
        ],
        borderColor: [
          "rgba(75, 192, 192, 1)",
          "rgba(255, 206, 86, 1)",
          "rgba(255, 99, 132, 1)"
        ],
        borderWidth: 1
      }]
    },
    options: {
      responsive: true,
      plugins: {
        title: {
          display: true,
          text: "Answer Accuracy Distribution"
        }
      }
    }
  });
});
