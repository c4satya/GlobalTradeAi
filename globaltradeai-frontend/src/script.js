function randomBetween(min, max) {
    return Math.floor(Math.random() * (max - min + 1)) + min;
}

function runAnalysis() {

    const product = document.getElementById("product").value;
    const country = document.getElementById("country").value;
    const quantity = document.getElementById("quantity").value;
    const cost = parseFloat(document.getElementById("cost").value) || 0;

    if (!product || !country) {
        alert("Please enter product and destination country.");
        return;
    }

    const risk = randomBetween(20, 80);
    const freight = randomBetween(500, 2500);
    const duty = randomBetween(200, 1200);
    const total = cost + freight + duty;
    const time = randomBetween(15, 35);

    const licenses = [
        "IEC Required",
        "GST Valid",
        "Export License Required",
        "Phytosanitary Certificate"
    ];

    document.getElementById("results").classList.remove("hidden");

    document.getElementById("riskCircle").innerText = risk + "%";
    document.getElementById("freight").innerText = "$" + freight;
    document.getElementById("duty").innerText = "$" + duty;
    document.getElementById("total").innerText = "$" + total;
    document.getElementById("time").innerText = time;
    document.getElementById("route").innerText = "Mumbai → Dubai → Rotterdam";
    document.getElementById("incoterm").innerText = "FOB";
    document.getElementById("payment").innerText = "Letter of Credit";
    document.getElementById("hs").innerText = "8471.30";

    const licenseList = document.getElementById("licenses");
    licenseList.innerHTML = "";

    licenses.forEach(function(item) {
        const li = document.createElement("li");
        li.innerText = item;
        licenseList.appendChild(li);
    });

    // Change risk color dynamically
    const riskCircle = document.getElementById("riskCircle");

    if (risk < 40) {
        riskCircle.style.background = "#22c55e";
    } else if (risk < 70) {
        riskCircle.style.background = "#facc15";
    } else {
        riskCircle.style.background = "#ef4444";
    }
}
