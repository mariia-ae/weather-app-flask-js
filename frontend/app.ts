const button = document.getElementById("searchBtn") as HTMLButtonElement;
const input = document.getElementById("cityInput") as HTMLInputElement;
const result = document.getElementById("weatherResult") as HTMLDivElement;
const historyDiv = document.getElementById("searchHistory") as HTMLDivElement;
const clearBtn = document.getElementById("clearBtn") as HTMLButtonElement;

input.focus();

let searchHistory:string[] = JSON.parse(localStorage.getItem("weatherstory") || "[]");

function searchCity() {
    const city = input.value.trim();
    if (!city) {
        result.innerHTML = "Bitte Stadt eingeben";
        return;
    }
    result.innerHTML = "<div class='loading'>Loading...</div>";
    fetch(`http://127.0.0.1:5000/weather?city=${city}`)
    .then(response => response.json())
    .then(data => {
        console.log(data);

        if (data.error) {
            result.innerHTML = data.error;
            return;
        }
        if (!searchHistory.includes(data.city)){
            searchHistory.push(data.city);
            if (searchHistory.length > 5)
                searchHistory.pop();
            localStorage.setItem("weatherstory", JSON.stringify(searchHistory));
        }
        renderHistory();

        if (!data.description) {
            result.innerHTML = "Keine Wetterdaten";
            return;
        }
        let icon ="🌤️";
        const body = document.body;
        body.style.background = "";
        const desc = data.description.toLowerCase();

        if (desc.includes("klar") || desc.includes("sonnig")) {
            body.style.background =
                "linear-gradient(180deg, #4698e0, #07dfebb9)";
        }
        else if (desc.includes("regen")) {
            body.style.background =
                "linear-gradient(180deg, #616161, #9bc5c3)";
        }
        else if (desc.includes("wolke")) {
            body.style.background =
                "linear-gradient(180deg, #bdc3c7, #2c3e50)";
        }
        else if (desc.includes("schnee")) {
            body.style.background =
                "linear-gradient(180deg, #e6dada, #274046 )";
        }
        if (data.description.toLowerCase().includes("sonnig"))
            icon="☀️";
        else if (data.description.toLowerCase().includes("regen"))
            icon="🌧️";
        else if (data.description.toLowerCase().includes("wolke"))
            icon="☁️";
        else if (data.description.toLowerCase().includes("schnee"))
            icon="❄️";
        result.innerHTML = `
        <div class="weather-icon">${icon}</div>
        <div class="weather-temp">
            ${data.temperature}
        </div>
        <div class="weather-city">
            ${data.city}
        </div>
        <div class="weather-desc">
            ${data.description}
        </div>
        `;
    })
    .catch(error => {
        result.innerHTML = "Fehler beim Laden";
        console.error(error);
    });
}
button.addEventListener("click", searchCity);
input.addEventListener("keydown", function(event){
    if (event.key === "Enter") {
        searchCity();
        input.focus();
        input.select();
    }
    
});

function renderHistory() {
    historyDiv.innerHTML = "";
    searchHistory.forEach((city: string) => {
        const item = document.createElement("div");
        item.className = "history-item";
        item.textContent = city;
        item.addEventListener("click", () => {
            input.value = city;
            searchCity();
        });
        historyDiv.appendChild(item);
    });
}
clearBtn.addEventListener("click", () => {
    searchHistory = [];
    historyDiv.innerHTML ="";
    localStorage.removeItem("weatherstory");
});
renderHistory()