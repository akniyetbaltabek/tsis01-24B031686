"use strict";

function applyLanguage(language) {
  const strings = portfolioContent[language];
  document.documentElement.lang = language;
  document.querySelector('meta[name="description"]').content =
    strings.description;
  document.querySelectorAll("[data-i18n]").forEach((element) => {
    element.textContent = strings[element.dataset.i18n];
  });
  document.querySelectorAll("[data-label]").forEach((element) => {
    element.setAttribute("aria-label", strings[element.dataset.label]);
  });
}

const storageKey = "portfolio.lang";
const languages = [...document.querySelectorAll(".languages button")];

function savedLanguage() {
  try {
    const value = localStorage.getItem(storageKey);
    return ["kk", "ru", "en"].includes(value) ? value : "en";
  } catch {
    return "en";
  }
}

function selectLanguage(language) {
  applyLanguage(language);
  for (const button of languages) {
    button.setAttribute(
      "aria-pressed",
      String(button.dataset.label === language),
    );
  }
}

const menu = document.querySelector("#menu");
const index = document.querySelector("#index");
const mobile = matchMedia("(max-width: 760px)");
const links = [...index.querySelectorAll("a")];
const sections = links.map((link) => document.querySelector(link.hash));

function setMenu(open) {
  menu.hidden = !mobile.matches;
  index.hidden = mobile.matches && !open;
  menu.setAttribute("aria-expanded", String(mobile.matches && open));
}

index.classList.add("enhanced");
setMenu(false);
let previousIndexLink = null;
mobile.addEventListener("change", () => {
  const focused = document.activeElement;
  const collapsing = mobile.matches && index.contains(focused);
  const expanding = !mobile.matches && focused === menu;

  setMenu(false);
  if (collapsing) {
    previousIndexLink = focused;
    menu.focus();
  } else if (expanding) {
    const target = previousIndexLink || index.querySelector("[aria-current]") || links[0];
    target.focus();
  }
  if (!mobile.matches) previousIndexLink = null;
});
menu.addEventListener("click", () => setMenu(index.hidden));

document.addEventListener("keydown", (event) => {
  if (event.key === "Escape" && mobile.matches && !index.hidden) {
    setMenu(false);
    menu.focus();
  }
});

document.addEventListener("click", (event) => {
  if (!menu.contains(event.target) && !index.contains(event.target))
    setMenu(false);
});

document.addEventListener("focusin", (event) => {
  if (!event.target.closest("header, nav")) setMenu(false);
});

index.addEventListener("click", (event) => {
  const link = event.target.closest("a");
  if (!link || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey)
    return;
  setMenu(false);
  document.querySelector(link.hash).focus({ preventScroll: true });
});

function readingSection() {
  const threshold = document.querySelector("header").offsetHeight + 30;
  const atEnd =
    window.scrollY + innerHeight >= document.documentElement.scrollHeight - 2;
  let current = sections[0];
  for (const section of sections) {
    if (section.getBoundingClientRect().top <= threshold) current = section;
  }
  if (atEnd) {
    const target = sections.find(
      (section) => "#" + section.id === location.hash,
    );
    current =
      target && target.getBoundingClientRect().top >= threshold - 20
        ? target
        : sections[sections.length - 1];
  }
  return current;
}

function markSection() {
  const current = readingSection();
  for (const link of links) {
    if (link.hash === "#" + current.id)
      link.setAttribute("aria-current", "location");
    else link.removeAttribute("aria-current");
  }
}

function initializeLanguages() {
  if (typeof portfolioContent === "undefined" || !portfolioContent) return;

  const keys = [
    "description",
    ...Array.from(document.querySelectorAll("[data-i18n]"), (el) => el.dataset.i18n),
    ...Array.from(document.querySelectorAll("[data-label]"), (el) => el.dataset.label),
  ];
  const ready = languages.every((button) => {
    const strings = portfolioContent[button.dataset.label];
    return keys.every((key) => typeof strings?.[key] === "string" && strings[key].trim());
  });
  if (!ready) return;

  selectLanguage(savedLanguage());

  for (const button of languages) {
    button.addEventListener("click", () => {
      const language = button.dataset.label;
      const section = readingSection();
      const before = section.getBoundingClientRect();
      const headerHeight = document.querySelector("header").offsetHeight;
      const bottomAligned =
        before.top > headerHeight + 30 &&
        window.scrollY + innerHeight >= document.documentElement.scrollHeight - 2;
      const progress = Math.max(0, (headerHeight - before.top) / before.height);
      selectLanguage(language);
      const after = section.getBoundingClientRect();
      const desiredTop = progress
        ? headerHeight - progress * after.height
        : before.top;
      if (bottomAligned) {
        window.scrollBy(0, after.top - headerHeight - 16);
      } else {
        window.scrollBy(0, after.top - desiredTop);
      }
      markSection();
      try {
        localStorage.setItem(storageKey, language);
      } catch {
        // The selected language still works for this visit.
      }
    });
  }

  for (const button of languages) button.disabled = false;
}

initializeLanguages();

window.addEventListener("scroll", markSection, { passive: true });
window.addEventListener("resize", markSection);
window.addEventListener("hashchange", markSection);
markSection();
