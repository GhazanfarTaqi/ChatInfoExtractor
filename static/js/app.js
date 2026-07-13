async function extractData(){


    let history =
    document.getElementById("history").value;


    let formData = new FormData();


    formData.append(
        "history",
        history
    );


    let response = await fetch(
        "/extract",
        {
            method:"POST",
            body:formData
        }
    );


    let data = await response.json();


    document.getElementById("result")
    .textContent =
    data.result;


}