const form = document.getElementById("predictionForm");

const result = document.getElementById("result");

const prediction = document.getElementById("prediction");

const error = document.getElementById("error");

const predictButton = document.getElementById("predictButton");


form.addEventListener("submit", async function (event) {

    event.preventDefault();


    // Hide previous result and error

    result.classList.add("hidden");

    error.classList.add("hidden");


    // Get values

    const evaluation =
        document.getElementById("evaluation").value;

    const projects =
        document.getElementById("projects").value;

    const monthlyHours =
        document.getElementById("monthlyHours").value;

    const companyTime =
        document.getElementById("companyTime").value;

    const workAccident =
        document.getElementById("workAccident").value;

    const promotion =
        document.getElementById("promotion").value;

    const department =
        document.getElementById("department").value;

    const salary =
        document.getElementById("salary").value;


    // Validate

    if (
        evaluation === "" ||
        projects === "" ||
        monthlyHours === "" ||
        companyTime === "" ||
        workAccident === "" ||
        promotion === "" ||
        department === "" ||
        salary === ""
    ) {

        alert("Please fill in all fields.");

        return;
    }


    // Disable button

    predictButton.disabled = true;

    predictButton.innerText = "Predicting...";


    try {

        const response = await fetch("/predict", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({

                last_evaluation: Number(evaluation),

                number_project: Number(projects),

                average_montly_hours: Number(monthlyHours),

                time_spend_company: Number(companyTime),

                Work_accident: Number(workAccident),

                promotion_last_5years: Number(promotion),

                dept: department,

                salary: salary

            })

        });


        // Check API response

      if (!response.ok) {

    const errorText = await response.text();

    console.error("FastAPI Error:", errorText);

    throw new Error(
        `Server Error (${response.status}): ${errorText}`
    );
}


        // Get successful response

        const data = await response.json();

        console.log(
            "API Response:",
            data
        );


        // Show prediction

        prediction.innerText =
            Number(data.prediction).toFixed(2);

        result.classList.remove("hidden");


    } catch (err) {

        console.error(
            "Prediction Error:",
            err
        );

        error.innerText =
            err.message ||
            "Unable to predict employee satisfaction.";

        error.classList.remove("hidden");

    }


    // Enable button again

    predictButton.disabled = false;

    predictButton.innerText =
        "Predict Satisfaction";

});

