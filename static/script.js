
// Ask Anything
document.getElementById("askForm").onsubmit = async (e) => {

    e.preventDefault();

    const formData = new FormData(e.target);

    const loading = document.getElementById("ans-loading");
    const answer = document.getElementById("answer");

    loading.style.display = "block";
    answer.innerText = "";

    try {

        const res = await fetch("/ask", {
            method: "POST",
            body: formData
        });

        const data = await res.json();

        if (!res.ok) {
            throw new Error(data.error || "Something went wrong");
        }

        answer.innerText = data.response;

    } catch (error) {

        answer.innerText = "Error: " + error.message;

    } finally {

        loading.style.display = "none";

    }
};


// Email Summarizer
document.getElementById("emailForm").onsubmit = async (e) => {

    e.preventDefault();

    const formData = new FormData(e.target);

    const loading = document.getElementById("summary-loading");
    const summary = document.getElementById("summary");

    loading.style.display = "block";
    summary.innerText = "";

    try {

        const res = await fetch("/summarize", {
            method: "POST",
            body: formData
        });

        const data = await res.json();

        if (!res.ok) {
            throw new Error(data.error || "Something went wrong");
        }

        summary.innerText = data.response;

    } catch (error) {

        summary.innerText = "Error: " + error.message;

    } finally {

        loading.style.display = "none";

    }

};
