(() => {
    const MAPS_CHOICE = "ccc-google-maps-enabled";
    const IDENTITY_CHOICE = "ccc-google-identity-enabled";
    let mapsScriptPromise;

    function wasChosen(key) {
        try {
            return window.sessionStorage.getItem(key) === "yes";
        } catch (error) {
            console.warn("This browser could not remember the third-party choice for this tab.", error);
            return false;
        }
    }

    function rememberChoice(key) {
        try {
            window.sessionStorage.setItem(key, "yes");
        } catch (error) {
            console.warn("This browser could not remember the third-party choice for this tab.", error);
        }
    }

    function setStatus(button, message) {
        const status = document.getElementById(button.dataset.googleChoiceStatus);
        if (status) {
            status.hidden = false;
            status.textContent = message;
        }
    }

    function clearStatus(button) {
        const status = document.getElementById(button.dataset.googleChoiceStatus);
        if (status) {
            status.hidden = true;
            status.textContent = "";
        }
    }

    function runMapsCallback(button) {
        const callback = window[button.dataset.googleMapsCallback || "initMap"];
        if (typeof callback !== "function") {
            return Promise.reject(new Error("Google Maps callback is unavailable."));
        }
        return Promise.resolve().then(callback);
    }

    function loadMapsScript(button) {
        if (mapsScriptPromise) {
            return mapsScriptPromise.then(() => runMapsCallback(button));
        }

        const params = new URLSearchParams({
            key: button.dataset.googleMapsKey,
            loading: "async",
        });
        if (button.dataset.googleMapsLibraries) {
            params.set("libraries", button.dataset.googleMapsLibraries);
        }

        const script = document.createElement("script");
        script.src = `https://maps.googleapis.com/maps/api/js?${params}`;
        script.async = true;
        mapsScriptPromise = new Promise((resolve, reject) => {
            script.onload = resolve;
            script.onerror = () => reject(new Error("Google Maps could not be loaded."));
            document.head.append(script);
        });
        mapsScriptPromise.catch(() => {
            mapsScriptPromise = undefined;
        });
        return mapsScriptPromise;
    }

    function loadMaps(button) {
        const consentId = button.dataset.requiresGoogleMapsConsent;
        if (consentId && !document.getElementById(consentId)?.checked) {
            setStatus(button, "Choose to share this address with Google Maps before enabling address suggestions.");
            document.getElementById(consentId)?.focus();
            return;
        }

        const key = button.dataset.googleMapsKey;
        if (!key) {
            setStatus(button, "Google Maps is not configured for this site.");
            return;
        }

        if (!button.hasAttribute("data-google-choice-no-remember")) {
            rememberChoice(button.dataset.googleChoiceStorageKey || MAPS_CHOICE);
        }
        clearStatus(button);
        button.disabled = true;
        button.textContent = "Loading Google Maps...";

        const loadPromise = (window.google?.maps?.importLibrary
            ? Promise.resolve()
            : loadMapsScript(button)
        ).then(() => runMapsCallback(button));
        loadPromise.then(() => {
            button.disabled = false;
            button.hidden = true;
        }).catch((error) => {
            console.error("Unable to initialize the selected Google Maps feature.", error);
            button.disabled = false;
            button.textContent = button.dataset.googleChoiceLabel;
            setStatus(button, "Google Maps could not be loaded. You can try again or continue without the map.");
        });
    }

    function loadIdentity(button) {
        if (!button.hasAttribute("data-google-choice-no-remember")) {
            rememberChoice(button.dataset.googleChoiceStorageKey || IDENTITY_CHOICE);
        }
        button.disabled = true;
        button.textContent = "Loading Google sign-in...";

        const script = document.createElement("script");
        script.src = "https://accounts.google.com/gsi/client";
        script.async = true;
        script.onerror = () => {
            button.disabled = false;
            button.textContent = button.dataset.googleChoiceLabel;
            setStatus(button, "Google sign-in could not be loaded. You can try again or use another sign-in method.");
        };
        script.onload = () => {
            button.hidden = true;
            setStatus(button, "Google sign-in is ready.");
        };
        document.head.append(script);
    }

    document.querySelectorAll("[data-google-maps-choice]").forEach((button) => {
        button.dataset.googleChoiceLabel = button.textContent.trim();
        const loadIfChosen = () => loadMaps(button);
        const choiceKey = button.dataset.googleChoiceStorageKey || MAPS_CHOICE;
        if (!button.hasAttribute("data-google-choice-manual") && wasChosen(choiceKey)) {
            loadIfChosen();
        } else {
            button.addEventListener("click", loadIfChosen);
        }
    });

    document.querySelectorAll("[data-google-identity-choice]").forEach((button) => {
        button.dataset.googleChoiceLabel = button.textContent.trim();
        const loadIfChosen = () => loadIdentity(button);
        const choiceKey = button.dataset.googleChoiceStorageKey || IDENTITY_CHOICE;
        if (!button.hasAttribute("data-google-choice-manual") && wasChosen(choiceKey)) {
            loadIfChosen();
        } else {
            button.addEventListener("click", loadIfChosen);
        }
    });
})();
