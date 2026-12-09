const audio = document.getElementById("audio");

if (audio) {
    const id = audio.dataset.cancion;

    if (sessionStorage.getItem("cancion") === id) {
        audio.currentTime = Number(sessionStorage.getItem("segundo")) || 0;
    } else {
        sessionStorage.setItem("cancion", id);
        sessionStorage.setItem("segundo", 0);
    }

    if (sessionStorage.getItem("pausada") !== id) {
        audio.play().catch(() => {});
    }

    audio.addEventListener("timeupdate", () => {
        sessionStorage.setItem("segundo", audio.currentTime);
    });

    audio.addEventListener("pause", () => {
        if (!audio.ended) {
            sessionStorage.setItem("pausada", id);
        }
    });
    audio.addEventListener("play", () => {
        sessionStorage.removeItem("pausada");
    });

    audio.addEventListener("ended", () => {
        sessionStorage.setItem("segundo", 0);
        document.getElementById("form-siguiente").submit();
    });
}
