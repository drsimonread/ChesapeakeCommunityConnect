let map;
const mapData = JSON.parse(document.getElementById("map-data").textContent);
const forums = typeof mapData === "string" ? JSON.parse(mapData) : mapData;
const infoWindowList = [];
const markerList = [];
let AdvancedMarkerElementClass;
let locationGroups = new Map();
const SPLIT_MARKERS_ZOOM = 14;

function getPosition(item) {
    const geoCode = item.fields.geoCode;
    const location =
        geoCode?.geometry?.location ||
        geoCode?.location ||
        geoCode;

    if (!location ||
        (typeof location.lat !== "number" && typeof location.lat !== "string") ||
        (typeof location.lng !== "number" && typeof location.lng !== "string")) {
        return null;
    }

    const lat = Number(location.lat);
    const lng = Number(location.lng);
    if (!Number.isFinite(lat) || !Number.isFinite(lng)) {
        return null;
    }

    return { lat, lng };
}

function escapeHtml(value) {
    return String(value)
        .replaceAll("&", "&amp;")
        .replaceAll("<", "&lt;")
        .replaceAll(">", "&gt;")
        .replaceAll('"', "&quot;")
        .replaceAll("'", "&#x27;");
}

function showMapError(message) {
    const status = document.getElementById("map-status");
    if (status) {
        status.hidden = false;
        status.textContent = message;
    }
}

function closeInfoWindows() {
    for (const openWindow of infoWindowList) {
        openWindow.close();
    }
}

function openPostListMarker(group) {
    const postCount = group.posts.length;
    const markerContent = document.createElement("div");
    markerContent.style.cssText =
        "display:flex;align-items:center;justify-content:center;" +
        "min-width:32px;height:32px;padding:0 6px;box-sizing:border-box;" +
        "border:3px solid var(--color-surface);border-radius:18px;background:var(--color-danger);" +
        "color:var(--color-text-inverse);font:700 14px Arial,sans-serif;" +
        "box-shadow:0 2px 7px var(--color-shadow);";
    markerContent.textContent = String(postCount);
    markerContent.setAttribute("aria-label", `${postCount} posts at this location`);

    const marker = new AdvancedMarkerElementClass({
        position: group.position,
        map,
        title: `${postCount} posts at this location`,
        content: markerContent,
    });

    let content = `<h3>${postCount} posts at this location</h3><div>`;
    for (const item of group.posts) {
        const title = escapeHtml(item.fields.title);
        const description = escapeHtml(item.fields.description);
        const forumURL = `${window.location.origin}${window.location.pathname}post/${item.pk}`;
        content += `
            <div style="margin-bottom:10px;">
                <h4 style="margin:0 0 4px;"><a href="${forumURL}">${title}</a></h4>
                <p style="margin:0;">${description}</p>
            </div>
        `;
    }
    content += "</div>";

    const infowindow = new google.maps.InfoWindow({ content });
    marker.addListener("click", function() {
        closeInfoWindows();
        infowindow.open(map, marker);
    });

    markerList.push(marker);
    infoWindowList.push(infowindow);
}

function openIndividualMarker(item, position) {
    const title = escapeHtml(item.fields.title);
    const description = escapeHtml(item.fields.description);
    const forumURL = `${window.location.origin}${window.location.pathname}post/${item.pk}`;
    const markerContent = document.createElement("div");
    markerContent.style.cssText =
        "width:24px;height:24px;border:3px solid var(--color-surface);border-radius:50% 50% 50% 0;" +
        "background:var(--color-link-hover);transform:rotate(-45deg);" +
        "box-shadow:0 2px 7px var(--color-shadow);";

    const marker = new AdvancedMarkerElementClass({
        position,
        map,
        title: item.fields.title,
        content: markerContent,
    });
    const infowindow = new google.maps.InfoWindow({
        content: `
            <h3>${title}</h3>
            <p>${description}</p>
            <a href="${forumURL}">See More</a>
        `
    });

    marker.addListener("click", function() {
        closeInfoWindows();
        infowindow.open(map, marker);
    });

    markerList.push(marker);
    infoWindowList.push(infowindow);
}

// groups posts by location, so posts at the same place share one numbered pin
function buildLocationGroups(items) {
    locationGroups = new Map();
    for (const item of items) {
        const position = getPosition(item);
        if (!position) continue;

        const locationKey = `${position.lat},${position.lng}`;
        if (!locationGroups.has(locationKey)) {
            locationGroups.set(locationKey, { position, posts: [] });
        }
        locationGroups.get(locationKey).posts.push(item);
    }
}

function renderMarkers() {
    for (const marker of markerList) {
        marker.map = null;
    }
    markerList.length = 0;
    closeInfoWindows();

    if (map.getZoom() >= SPLIT_MARKERS_ZOOM) {
        for (const group of locationGroups.values()) {
            if (group.posts.length === 1) {
                openIndividualMarker(group.posts[0], group.position);
                continue;
            }

            group.posts.forEach((item, index) => {
                const ring = Math.floor(index / 8);
                const angleIndex = index % 8;
                const angle = (angleIndex * 45 * Math.PI) / 180;
                const distance = 0.00045 * (ring + 1);
                const position = {
                    lat: group.position.lat + Math.sin(angle) * distance,
                    lng: group.position.lng + Math.cos(angle) * distance,
                };
                openIndividualMarker(item, position);
            });
        }
    } else {
        for (const group of locationGroups.values()) {
            if (group.posts.length === 1) {
                openIndividualMarker(group.posts[0], group.position);
            } else {
                openPostListMarker(group);
            }
        }
    }
}

async function initMap() {
    try {
        const mapElement = document.getElementById("map");
        mapElement.hidden = false;
        const { Map } = await google.maps.importLibrary("maps");
        map = new Map(mapElement, {
            center: { lat: 38.9, lng: -77.0 }, // Chesapeake Bay Area
            zoom: 8,
            mapId: "946a9c10600de2ba",
        });
        const { AdvancedMarkerElement } = await google.maps.importLibrary("marker");
        AdvancedMarkerElementClass = AdvancedMarkerElement;

        // shows only the posts that match the filter, if one is set (issue #78)
        buildLocationGroups(matchingPosts(currentFilters()));
        renderMarkers();
        map.addListener("zoom_changed", renderMarkers);
    } catch (error) {
        console.error("Unable to initialize Google Maps.", error);
        showMapError("The map could not be loaded. Please verify the Google Maps API key and website restrictions.");
        throw error;
    }
}

function setAddressStatus(message) {
    const status = document.getElementById("google-address-status");
    if (status) {
        status.hidden = false;
        status.textContent = message;
    }
}

async function initGuestAddressAutocomplete() {
    const address = document.getElementById("address");
    if (!address || address.tagName === "GMP-PLACE-AUTOCOMPLETE") return;

    try {
        const { PlaceAutocompleteElement } = await google.maps.importLibrary("places");
        const autocomplete = new PlaceAutocompleteElement({
            name: address.name,
            maxlength: address.maxLength,
            value: address.value,
            placeholder: address.labels[0]?.textContent.replace(/:\s*$/, "") || "Address",
            noInputIcon: true,
        });
        autocomplete.id = address.id;
        autocomplete.className = address.className;

        let selectedPlace;
        autocomplete.addEventListener("input", () => {
            if (selectedPlace) {
                document.getElementById("city").value = "";
                document.getElementById("state").value = "";
                document.getElementById("zipcode").value = "";
            }
            selectedPlace = undefined;
        });
        autocomplete.addEventListener("gmp-select", async ({ placePrediction }) => {
            const place = placePrediction.toPlace();
            selectedPlace = place;
            autocomplete.value = placePrediction.text.toString();
            autocomplete.dispatchEvent(new Event("input", { bubbles: true }));
            selectedPlace = place;

            try {
                await place.fetchFields({ fields: ["addressComponents", "formattedAddress"] });
            } catch (error) {
                console.warn("Could not retrieve the selected address details.", error);
                setAddressStatus("Address details could not be filled. You can enter them manually.");
                return;
            }
            if (selectedPlace !== place) return;

            autocomplete.value = place.formattedAddress || autocomplete.value;
            const components = place.addressComponents || [];
            const component = (type) => components.find((item) => item.types.includes(type));
            const city = component("locality") || component("postal_town");
            const state = component("administrative_area_level_1");
            const postalCode = component("postal_code");
            const postalSuffix = component("postal_code_suffix");

            if (city) document.getElementById("city").value = city.longText;
            if (state) document.getElementById("state").value = state.shortText;
            if (postalCode) {
                document.getElementById("zipcode").value =
                    `${postalCode.longText}${postalSuffix ? `-${postalSuffix.longText}` : ""}`;
            }
            setAddressStatus("Address suggestions are enabled. City, state, and ZIP fill when available.");
        });

        address.replaceWith(autocomplete);
        setAddressStatus("Address suggestions are enabled. Choose a suggestion to fill address details.");
    } catch (error) {
        console.error("Unable to enable Google Maps address suggestions.", error);
        setAddressStatus("Address suggestions could not be loaded. You can enter the address manually.");
        throw error;
    }
}

// ---- map filter (issue #78) ----
// filters the pins and the "Upload descriptions" list as the user types or ticks topics, without reloading
// the page. it matches what the server does for ?q= and t=: the text must appear in the title or content,
// and the post must have every ticked topic. the url is updated so a filtered map can be shared or refreshed.

function currentFilters() {
    const query = (document.getElementById("id_q")?.value || "").trim().toLowerCase();
    const tags = [...document.querySelectorAll("#id_t input[type=checkbox]:checked")].map((box) => box.value);
    const projectType = document.getElementById("filter-project-type")?.value || "";
    const projectStatus = document.getElementById("filter-project-status")?.value || "";

    return { query, tags, projectType, projectStatus };
}

function postMatches(item, { query, tags, projectType, projectStatus }) {
    const fields = item.fields;
    const text = `${fields.title || ""} ${fields.content || ""}`.toLowerCase();
    const postTags = (fields.tags || []).map(String);

    return (!query || text.includes(query))
        && tags.every((tag) => postTags.includes(tag))
        && (!projectType || fields.project_type === projectType)
        && (!projectStatus || fields.project_status === projectStatus);
}

function matchingPosts(filters) {
    return forums.filter((item) => postMatches(item, filters));
}

function applyFilters() {
    const filters = currentFilters();
    const matches = matchingPosts(filters);
    const matchingIds = new Set(matches.map((item) => String(item.pk)));

    if (map && AdvancedMarkerElementClass) {
        buildLocationGroups(matches);
        renderMarkers();
    }

    for (const article of document.querySelectorAll(".upload-description[data-post-id]")) {
        article.hidden = !matchingIds.has(article.dataset.postId);
    }

    const filtered = Boolean(
        filters.query || filters.tags.length ||
        filters.projectType || filters.projectStatus
    );

    const uploadsEmpty = document.getElementById("uploads-empty");
    if (uploadsEmpty) uploadsEmpty.hidden = matches.length > 0;

    const clear = document.getElementById("clear-filters");
    if (clear) clear.hidden = !filtered;

    const count = document.getElementById("filter-count");
    if (count) {
        count.textContent = filtered ? `Showing ${matches.length} of ${forums.length} posts.` : "";
    }

    const url = new URL(window.location.href);

    url.searchParams.delete("q");
    url.searchParams.delete("t");
    url.searchParams.delete("project_type");
    url.searchParams.delete("project_status");

    if (filters.query)
        url.searchParams.set("q", document.getElementById("id_q").value.trim());

    for (const tag of filters.tags)
        url.searchParams.append("t", tag);

    if (filters.projectType)
        url.searchParams.set("project_type", filters.projectType);

    if (filters.projectStatus)
        url.searchParams.set("project_status", filters.projectStatus);

    window.history.replaceState(null, "", url);
}

function filterTopicList() {
    const term = (document.getElementById("topic-search")?.value || "").trim().toLowerCase();
    let shown = 0;

    for (const row of document.querySelectorAll("#id_t .map-tag-row")) {
        const checked = row.querySelector("input[type=checkbox]")?.checked;
        const show = !term || checked || row.textContent.toLowerCase().includes(term);
        row.hidden = !show;
        if (show) shown += 1;
    }

    const empty = document.getElementById("topic-search-empty");
    if (empty) empty.hidden = shown > 0;
}

function setUpMapFilter() {
    const form = document.querySelector(".map-search-form");
    if (!form) return;

    let typingTimer;

    form.addEventListener("submit", (event) => {
        event.preventDefault();
        clearTimeout(typingTimer);
        applyFilters();
    });

    document.getElementById("id_q")?.addEventListener("input", () => {
        clearTimeout(typingTimer);
        typingTimer = setTimeout(applyFilters, 200);
    });

    document.getElementById("id_t")?.addEventListener("change", () => {
        applyFilters();
        filterTopicList();
    });

    document.getElementById("filter-project-type")?.addEventListener("change", applyFilters);

    document.getElementById("filter-project-status")?.addEventListener("change", applyFilters);

    document.getElementById("topic-search")?.addEventListener("input", filterTopicList);

    document.getElementById("topic-search")?.addEventListener("keydown", (event) => {
        if (event.key !== "Escape" || !event.target.value) return;
        event.preventDefault();
        event.target.value = "";
        filterTopicList();
    });

    document.getElementById("clear-filters")?.addEventListener("click", (event) => {
        event.preventDefault();

        document.getElementById("id_q").value = "";
        document.getElementById("filter-project-type").value = "";
        document.getElementById("filter-project-status").value = "";

        for (const box of document.querySelectorAll("#id_t input[type=checkbox]"))
            box.checked = false;

        document.getElementById("topic-search").value = "";

        filterTopicList();
        applyFilters();
    });

    applyFilters();
}

window.gm_authFailure = function() {
    showMapError("The map could not be loaded because this website is not authorized to use the Google Maps API key.");
};


document.addEventListener("DOMContentLoaded", function () {
    setUpMapFilter();

    const choice = document.getElementById("post-access-choice");
    const guestForm = document.getElementById("post-form");
    const guestChoiceForm = document.getElementById("guest-choice-form");
    const changeMethod = document.getElementById("back-to-post-choice");

    guestChoiceForm?.addEventListener("submit", (event) => {
        event.preventDefault();
        choice.hidden = true;
        guestForm.hidden = false;
        document.getElementById("email").focus();
    });

    changeMethod?.addEventListener("click", (event) => {
        event.preventDefault();
        guestForm.hidden = true;
        choice.hidden = false;
        document.getElementById("continue-as-guest").focus();
    });

    if (!guestForm.hidden) {
        document.getElementById("email").focus();
    }
});
