"use strict";

const header = document.querySelector("header");
const menu = document.querySelector("#menu");
const index = document.querySelector("#index");
const mobile = matchMedia("(max-width: 760px)");
const links = [...index.querySelectorAll("a")];
const sections = links.map((link) => document.querySelector(link.hash));
let previousIndexLink = null;

const languageButtons = [...document.querySelectorAll(".languages button")];
const supportedLanguages = languageButtons.map((button) => button.dataset.label);
const textElements = [...document.querySelectorAll("[data-i18n]")];
const labelledElements = [...document.querySelectorAll("[data-label]")];
const description = document.querySelector('meta[name="description"]');
const storageKey = "portfolio.lang";
const defaultLanguage = "en";

// Navigation and keyboard focus
function setMenu(open) {
  const onMobile = mobile.matches;
  menu.hidden = !onMobile;
  index.hidden = onMobile && !open;
  menu.setAttribute("aria-expanded", String(onMobile && open));
}

function handleLayoutChange() {
  // Hiding a focused control can move focus to the document body.
  const focused = document.activeElement;
  setMenu(false);

  if (mobile.matches) {
    if (index.contains(focused)) {
      previousIndexLink = focused;
      menu.focus();
    }
    return;
  }

  if (focused === menu) {
    const target = previousIndexLink || index.querySelector("[aria-current]") || links[0];
    target.focus();
  }
  previousIndexLink = null;
}

function followIndexLink(event) {
  const link = event.target.closest("a");
  if (!link || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
  setMenu(false);
  document.querySelector(link.hash).focus({ preventScroll: true });
}

function initializeNavigation() {
  index.classList.add("enhanced");
  setMenu(false);
  mobile.addEventListener("change", handleLayoutChange);
  menu.addEventListener("click", () => setMenu(index.hidden));
  index.addEventListener("click", followIndexLink);

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && mobile.matches && !index.hidden) {
      setMenu(false);
      menu.focus();
    }
  });
  document.addEventListener("click", (event) => {
    if (!menu.contains(event.target) && !index.contains(event.target)) setMenu(false);
  });
  document.addEventListener("focusin", (event) => {
    if (!event.target.closest("header, nav")) setMenu(false);
  });

  window.addEventListener("scroll", markSection, { passive: true });
  window.addEventListener("resize", markSection);
  window.addEventListener("hashchange", markSection);
}

// Section tracking and reading position
const sectionOffset = 30;
const anchorGap = 16; // Matches the CSS scroll margin below the sticky header.

function atPageEnd() {
  return window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 2;
}

function readingSection(headerHeight, atEnd) {
  if (atEnd) {
    // Short final sections may never reach the top of the viewport.
    const target = sections.find((section) => "#" + section.id === location.hash);
    if (target && target.getBoundingClientRect().top >= headerHeight + 10) return target;
    return sections[sections.length - 1];
  }

  let current = sections[0];
  for (const section of sections) {
    if (section.getBoundingClientRect().top <= headerHeight + sectionOffset) current = section;
  }
  return current;
}

function markSection() {
  const current = readingSection(header.offsetHeight, atPageEnd());
  for (const link of links) {
    if (link.hash === "#" + current.id) link.setAttribute("aria-current", "location");
    else link.removeAttribute("aria-current");
  }
}

function changeLanguage(language) {
  const headerHeight = header.offsetHeight;
  const atEnd = atPageEnd();
  const section = readingSection(headerHeight, atEnd);
  const before = section.getBoundingClientRect();
  const progress = Math.max(0, (headerHeight - before.top) / before.height);

  applyLanguage(language);

  // Translated paragraphs can wrap differently. Keep the same relative reading position.
  const after = section.getBoundingClientRect();
  let desiredTop = before.top;
  if (atEnd && before.top > headerHeight + sectionOffset) {
    desiredTop = headerHeight + anchorGap;
  } else if (progress > 0) {
    desiredTop = headerHeight - progress * after.height;
  }
  window.scrollBy(0, after.top - desiredTop);
  markSection();
  saveLanguage(language);
}

// Optional browser storage
function readLanguage() {
  try {
    const value = localStorage.getItem(storageKey);
    return supportedLanguages.includes(value) ? value : defaultLanguage;
  } catch {
    return defaultLanguage;
  }
}

function saveLanguage(language) {
  try {
    localStorage.setItem(storageKey, language);
  } catch {
    // The current page remains translated even when persistence is unavailable.
  }
}

// Translation validation, rendering and startup
function translationsReady() {
  if (typeof portfolioContent === "undefined" || !portfolioContent) return false;
  const keys = [
    "description",
    ...textElements.map((element) => element.dataset.i18n),
    ...labelledElements.map((element) => element.dataset.label),
  ];
  return supportedLanguages.every((language) => {
    const strings = portfolioContent[language];
    return keys.every((key) => typeof strings?.[key] === "string" && strings[key].trim());
  });
}

function applyLanguage(language) {
  const strings = portfolioContent[language];
  document.documentElement.lang = language;
  description.content = strings.description;
  for (const element of textElements) {
    element.textContent = strings[element.dataset.i18n];
  }
  for (const element of labelledElements) {
    element.setAttribute("aria-label", strings[element.dataset.label]);
  }
  for (const button of languageButtons) {
    button.setAttribute("aria-pressed", String(button.dataset.label === language));
  }
}

function initializeLanguages() {
  if (!translationsReady()) return;
  applyLanguage(readLanguage());
  for (const button of languageButtons) {
    button.addEventListener("click", () => changeLanguage(button.dataset.label));
  }
  for (const button of languageButtons) button.disabled = false;
}

initializeNavigation();
initializeLanguages();
markSection();
