async function searchGames() {
    const searchTerm = document.getElementById("searchInput").value;

    const response = await fetch(
        `http://127.0.0.1:8000/games?search=${encodeURIComponent(searchTerm)}`
    );

    const games = await response.json();

    const results = document.getElementById("results");

    results.innerHTML = "";

    games.forEach(game => {
        results.innerHTML += `<p>${game.name}</p>`;
    });
}