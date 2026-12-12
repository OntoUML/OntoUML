// singlehtml writes sidebar links as #document-name#section.
// A URL can keep only one fragment, so use the section id.
document.querySelectorAll(".wy-menu a[href*='#']").forEach((link) => {
    const parts = link.getAttribute("href").split("#").filter(Boolean);
    if (parts.length > 1) {
        link.setAttribute("href", "#" + parts[parts.length - 1]);
    }
});
