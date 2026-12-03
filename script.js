const projects = [
  {
    id: "khansaa-school",
    category: "website",
    categoryLabel: "Web Design",
    icon: "</>",
    title: "Al-Khansaa School Website",
    description:
      "A multi-page school website with information, activities, contact, registration, and login pages.",
    tags: ["HTML", "CSS", "JavaScript", "Responsive pages"],
    preview: { kind: "website", path: "sites/khansaa/index.html" },
    videos: [],
    reports: [],
  },
  {
    id: "hall-in-one",
    category: "website",
    categoryLabel: "Web Design",
    icon: "H1",
    title: "Hall In One Golf Club Website",
    description:
      "A golf-club website concept with services, offers, a shop, booking, and supporting media.",
    tags: ["HTML", "CSS", "Multi-page website"],
    preview: { kind: "website", path: "sites/hall-in-one/index.html" },
    videos: [
      { title: "Website Promotion", path: "videos/hall-promo.mp4" },
      { title: "Drag Navigation Demo", path: "videos/hall-drag-demo.mp4" },
      { title: "Website Activity Demo 1", path: "videos/hall-activity-1.mp4" },
      { title: "Website Activity Demo 2", path: "videos/hall-activity-2.mp4" },
    ],
    reports: [],
    links: [{ label: "Open original project files", path: "sites/hall-in-one/index.html", icon: "↗" }],
  },
  {
    id: "golf-shop",
    category: "website",
    categoryLabel: "Web Design",
    icon: "G",
    title: "Golf Shop Website",
    description:
      "An online golf-shop concept with product, offers, service, and booking pages.",
    tags: ["HTML", "CSS", "JavaScript", "E-commerce concept"],
    preview: { kind: "website", path: "sites/golf-shop/index.html" },
    videos: [{ title: "Golf Website Demo", path: "videos/golf-site-demo.mp4" }],
    reports: [],
    links: [{ label: "Open original project files", path: "sites/golf-shop/index.html", icon: "↗" }],
  },
  {
    id: "tournament-manager",
    category: "application",
    categoryLabel: "Desktop Application",
    icon: "01",
    title: "Tournament Score Manager",
    description:
      "A desktop application for managing tournament events, participants, and scores, with initial and improved versions.",
    tags: ["Python", "Desktop app", "Data management"],
    preview: { kind: "source", path: "sites/tournament-source/main.py" },
    videos: [
      { title: "Initial Application Demo", path: "videos/tournament-initial.mp4" },
      { title: "Improved Application Demo", path: "videos/tournament-improved.mp4" },
      { title: "Clickable Design Prototype", path: "videos/tournament-clickable-design.mp4" },
    ],
    reports: [],
    links: [{ label: "View Python source", path: "sites/tournament-source/main.py", icon: "↗" }],
  },
  {
    id: "energy-forecasting",
    category: "application",
    categoryLabel: "AI & Data Project",
    icon: "AI",
    title: "Household Energy Consumption Forecasting",
    description:
      "An AI-assisted data project exploring household electricity-consumption forecasting through initial and improved Python models.",
    tags: ["Python", "Machine learning", "Data analysis", "AI-assisted"],
    preview: { kind: "source", path: "source/energy-model-improved.py" },
    videos: [
      { title: "Initial Model Demo", path: "videos/energy-model-initial.mp4" },
      { title: "Improved Model Demo", path: "videos/energy-model-improved.mp4" },
    ],
    reports: [],
    links: [
      { label: "View initial Python model", path: "source/energy-model-initial.py", icon: "↗" },
      { label: "View improved Python model", path: "source/energy-model-improved.py", icon: "↗" },
    ],
  },
  {
    id: "currency-converter",
    category: "application",
    categoryLabel: "Python Application",
    icon: "FX",
    title: "Currency Converter",
    description:
      "A Python currency-conversion assignment with newer and earlier versions. Run the Python source on a computer with Python installed.",
    tags: ["Python", "Application", "Source code"],
    preview: { kind: "source", path: "source/currency-converter-latest.py" },
    videos: [],
    reports: [],
    links: [{ label: "View another version", path: "source/currency-converter.py", icon: "↗" }],
  },
  {
    id: "adventures-of-a-child",
    category: "game",
    categoryLabel: "Game Development",
    icon: "▶",
    title: "Adventures of a Child",
    description:
      "A Godot game project with an improved source version, an earlier archive, gameplay footage, and development reports.",
    tags: ["Godot", "Game development", "BTEC"],
    preview: { kind: "game-source", path: "games/adventures-of-a-child/adventures-of-a-child/project.godot" },
    videos: [{ title: "Gameplay Demo", path: "videos/game-development-demo.mp4" }],
    reports: [],
    instructions: [
      "Install the Godot Engine on Windows.",
      "Open the extracted project at games/adventures-of-a-child/adventures-of-a-child/project.godot.",
      "Run the project from the Godot editor. A packaged Windows or browser build was not present in the supplied files.",
    ],
  },
  {
    id: "cybersecurity",
    category: "study",
    categoryLabel: "Cybersecurity",
    icon: "CY",
    title: "Cybersecurity Coursework",
    description:
      "Cybersecurity training assignments, an assessed task, and incident-management coursework.",
    tags: ["Cybersecurity", "Incident management", "Coursework"],
    preview: { kind: "notice", text: "Cybersecurity training assignments, assessed exercises, and incident-management coursework. Supporting reports are available upon request." },
    videos: [],
    reports: [],
  },
  {
    id: "technical-support",
    category: "study",
    categoryLabel: "IT Support & BTEC",
    icon: "IT",
    title: "IT Support & Technical Operations",
    description:
      "Practical coursework covering software management, user accounts, storage, hardware, peripherals, and disk setup.",
    tags: ["Technical support", "Windows", "Troubleshooting"],
    preview: { kind: "notice", text: "Selected project reports are available upon request." },
    videos: [
      { title: "Managing Software", path: "videos/technical-software-management.mp4" },
      { title: "Managing User Accounts", path: "videos/technical-user-accounts.mp4" },
      { title: "Managing Storage Devices", path: "videos/technical-storage.mp4" },
      { title: "Installing Hardware", path: "videos/technical-hardware.mp4" },
      { title: "Installing Peripheral Devices", path: "videos/technical-peripherals.mp4" },
      { title: "Disk Setup", path: "videos/technical-disk-setup.mp4" },
    ],
    reports: [],
  },
  {
    id: "web-development-coursework",
    category: "study",
    categoryLabel: "Web Development & BTEC",
    icon: "WD",
    title: "Web Development Coursework",
    description:
      "A set of assessed web-development activities documented alongside the Hall In One website project.",
    tags: ["Web development", "HTML", "Coursework"],
    preview: { kind: "notice", text: "Selected project reports are available upon request." },
    videos: [
      { title: "Website Promotion", path: "videos/hall-promo.mp4" },
      { title: "Drag Navigation Interaction", path: "videos/hall-drag-demo.mp4" },
    ],
    reports: [],
  },
  {
    id: "btec-business-design",
    category: "study",
    categoryLabel: "BTEC · Business & Design",
    icon: "BD",
    title: "Business Planning & Visual Design",
    description:
      "A cookie-caravan business-planning report and a visual-design assignment with its own demonstration video.",
    tags: ["Business planning", "Visual design", "BTEC"],
    preview: { kind: "notice", text: "Selected project reports are available upon request." },
    videos: [{ title: "Visual Design Assignment Demo", path: "source/btec-design-assignment/مهمة الرسوم 3/مهمة الرسوم 3/مهمة الرسوم 3/Black and White Phone Mockup Webinar Promotion Instagram Story (2).mp4" }],
    reports: [],
  },
];

const categoryNames = {
  website: "Websites",
  application: "Apps & AI",
  game: "Games",
  study: "Coursework",
};

const projectGrid = document.querySelector("#project-grid");
const searchInput = document.querySelector("#project-search");
const projectCount = document.querySelector("#project-count");
const emptyState = document.querySelector("#empty-state");
const filterButtons = [...document.querySelectorAll(".filter-button")];
const dialog = document.querySelector("#project-dialog");
const dialogCategory = document.querySelector("#dialog-category");
const dialogTitle = document.querySelector("#dialog-title");
const dialogDescription = document.querySelector("#dialog-description");
const dialogContent = document.querySelector("#dialog-content");
let activeFilter = "all";
let launchToken = "__PORTFOLIO_LAUNCH_TOKEN__";

function normalizeText(value) {
  return value.toLocaleLowerCase("en").normalize("NFKC");
}

function assetUrl(path) {
  return new URL(path.split("/").map(encodeURIComponent).join("/"), document.baseURI).href;
}

function createLink(link) {
  const anchor = document.createElement("a");
  anchor.className = "card-link";
  anchor.href = assetUrl(link.path);
  anchor.target = "_blank";
  anchor.rel = "noreferrer";

  const marker = document.createElement("span");
  marker.setAttribute("aria-hidden", "true");
  marker.textContent = link.icon;
  anchor.append(marker, document.createTextNode(link.label));

  return anchor;
}

function createProjectCard(project) {
  const card = document.createElement("article");
  card.className = "project-card";

  const topline = document.createElement("div");
  topline.className = "card-topline";

  const icon = document.createElement("span");
  icon.className = "project-icon";
  icon.setAttribute("aria-hidden", "true");
  icon.textContent = project.icon;

  const category = document.createElement("span");
  category.className = "category-label";
  category.textContent = project.categoryLabel;
  topline.append(icon, category);

  const title = document.createElement("h3");
  title.textContent = project.title;

  const description = document.createElement("p");
  description.textContent = project.description;

  const tags = document.createElement("div");
  tags.className = "card-tags";
  for (const tagText of project.tags) {
    const tag = document.createElement("span");
    tag.className = "card-tag";
    tag.textContent = tagText;
    tags.append(tag);
  }

  const actions = document.createElement("div");
  actions.className = "card-links";
  const previewButton = document.createElement("button");
  previewButton.className = "card-link project-open";
  previewButton.type = "button";
  previewButton.dataset.projectId = project.id;
  previewButton.textContent = "Open project";
  actions.append(previewButton);
  card.append(topline, title, description, tags, actions);
  return card;
}

function createSection(titleText) {
  const section = document.createElement("section");
  section.className = "dialog-section";
  const heading = document.createElement("h3");
  heading.textContent = titleText;
  section.append(heading);
  return section;
}

function showVideo(titleText, path) {
  const section = createSection(titleText);
  const video = document.createElement("video");
  video.className = "video-preview";
  video.controls = true;
  video.preload = "metadata";
  video.playsInline = true;
  const source = document.createElement("source");
  source.src = assetUrl(path);
  source.type = "video/mp4";
  video.append(source);
  section.append(video);
  return section;
}

function showDocument(titleText, path) {
  const details = document.createElement("details");
  details.className = "report-item";
  const summary = document.createElement("summary");
  summary.textContent = titleText;
  const frame = document.createElement("iframe");
  frame.className = "report-preview";
  frame.src = assetUrl(path);
  frame.title = titleText;
  frame.loading = "lazy";
  details.append(summary, frame);
  details.addEventListener("toggle", () => {
    if (details.open) {
      frame.loading = "eager";
    }
  });
  return details;
}

function showInstructions(instructions, className = "project-notice") {
  const panel = document.createElement("div");
  panel.className = className;
  if (Array.isArray(instructions)) {
    const list = document.createElement("ol");
    list.className = "project-instructions";
    for (const instruction of instructions) {
      const item = document.createElement("li");
      item.textContent = instruction;
      list.append(item);
    }
    panel.append(list);
  } else {
    panel.textContent = instructions;
  }
  return panel;
}

async function launchProject(project, button, output) {
  if (!launchToken) {
    output.textContent = "Launch controls are unavailable. Open the portfolio using start-portfolio.cmd.";
    return;
  }

  button.disabled = true;
  output.textContent = "Starting application...";
  try {
    const response = await fetch("/__launch", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "X-Portfolio-Token": launchToken,
      },
      body: JSON.stringify({ project: project.launch }),
    });
    const result = await response.json();
    if (!response.ok || !result.success) {
      throw new Error(result.error || `The local launcher returned ${response.status}.`);
    }
    output.textContent = `${result.message} (Process ID: ${result.processId})`;
  } catch (error) {
    output.textContent = `Unable to launch the application: ${error.message}`;
  } finally {
    button.disabled = false;
  }
}

function openProject(project) {
  dialogCategory.textContent = project.categoryLabel.toUpperCase();
  dialogTitle.textContent = project.title;
  dialogDescription.textContent = project.description;
  dialogContent.replaceChildren();
  const projectPreview = document.createElement("div");
  projectPreview.className = "project-preview-sections";

  if (project.preview?.kind === "website") {
    const section = createSection("Live website preview");
    const frame = document.createElement("iframe");
    frame.className = "project-preview";
    frame.src = assetUrl(project.preview.path);
    frame.title = `${project.title} live website preview`;
    frame.loading = "lazy";
    section.append(frame);
    projectPreview.append(section);
  } else if (project.preview?.kind === "notice") {
    projectPreview.append(showInstructions(project.preview.text));
  } else if (project.preview?.kind === "source") {
    const section = createSection("Source code preview");
    const frame = document.createElement("iframe");
    frame.className = "project-preview";
    frame.src = assetUrl(project.preview.path);
    frame.title = `${project.title} source code`;
    section.append(frame);
    projectPreview.append(section);
  } else if (project.preview?.kind === "game-source") {
    const section = createSection("Godot project file");
    const frame = document.createElement("iframe");
    frame.className = "project-preview";
    frame.src = assetUrl(project.preview.path);
    frame.title = `${project.title} Godot configuration`;
    section.append(frame);
    projectPreview.append(section);
  } else if (project.preview?.kind === "application" || project.preview?.kind === "game") {
    projectPreview.append(showInstructions(project.instructions));
    const launchSection = createSection(project.preview.kind === "game" ? "Launch the Windows game" : "Launch the Windows application");
    const button = document.createElement("button");
    button.className = "button button-primary launch-project";
    button.type = "button";
    button.textContent = project.preview.kind === "game" ? "Launch game" : "Launch application";
    const output = document.createElement("p");
    output.className = "launch-result";
    output.setAttribute("aria-live", "polite");
    if (location.protocol === "http:" && launchToken) {
      output.textContent = "The Windows application will start on this computer.";
      button.addEventListener("click", () => launchProject(project, button, output));
      launchSection.append(button, output);
    } else {
      button.hidden = true;
      output.textContent = "Desktop applications cannot run inside a public web browser. Watch the project demo videos or view the source files.";
      launchSection.append(output);
    }
    projectPreview.append(launchSection);
  }

  dialogContent.replaceChildren();
  if (project.videos.length > 0) {
    const videoHeading = project.videos.length > 1 ? "Project demonstration videos" : "Project demonstration video";
    for (const video of project.videos) {
      dialogContent.append(showVideo(`${videoHeading} · ${video.title}`, video.path));
    }
  } else {
    dialogContent.append(
      showInstructions("No project demonstration video was included in the supplied files.")
    );
  }

  if (project.reports.length > 0) {
    const section = createSection("Project reports · click a title to read");
    const reportList = document.createElement("div");
    reportList.className = "report-list";
    for (const [index, report] of project.reports.entries()) {
      const reportItem = showDocument(report.title, report.path);
      reportItem.open = index === 0;
      reportList.append(reportItem);
    }
    section.append(reportList);
    dialogContent.append(section);
  }

  dialogContent.append(projectPreview);

  if (project.instructions && project.preview?.kind !== "application" && project.preview?.kind !== "game") {
    dialogContent.append(showInstructions(project.instructions));
  }

  if (project.links?.length > 0) {
    const section = createSection("Project files");
    const links = document.createElement("div");
    links.className = "dialog-links";
    for (const link of project.links) {
      links.append(createLink(link));
    }
    section.append(links);
    dialogContent.append(section);
  }

  dialog.showModal();
}

function renderProjects() {
  const query = normalizeText(searchInput.value.trim());
  const visibleProjects = projects.filter((project) => {
    const matchesCategory =
      activeFilter === "all" ||
      project.category === activeFilter ||
      (activeFilter === "application" && project.category === "game");
    const searchableText = normalizeText([
      project.title,
      project.description,
      project.categoryLabel,
      ...project.tags,
    ].join(" "));
    return matchesCategory && searchableText.includes(query);
  });

  projectGrid.replaceChildren(...visibleProjects.map(createProjectCard));
  projectCount.textContent = String(visibleProjects.length);
  emptyState.hidden = visibleProjects.length > 0;
}

async function initializeLauncher() {
  if (
    location.protocol !== "http:" ||
    location.hostname !== "127.0.0.1" ||
    location.port !== "8765"
  ) {
    launchToken = "";
    return;
  }

  try {
    const response = await fetch("/__session");
    if (!response.ok) {
      throw new Error(`Local portfolio launcher returned ${response.status}.`);
    }
    const session = await response.json();
    launchToken = session.token;
  } catch (error) {
    console.error("Could not initialize the local application launcher.", error);
  }
}

for (const button of filterButtons) {
  button.addEventListener("click", () => {
    activeFilter = button.dataset.filter;
    for (const filterButton of filterButtons) {
      const isActive = filterButton === button;
      filterButton.classList.toggle("is-active", isActive);
      filterButton.setAttribute("aria-pressed", String(isActive));
    }
    renderProjects();
  });
}

projectGrid.addEventListener("click", (event) => {
  const button = event.target.closest(".project-open");
  if (!button) {
    return;
  }
  const project = projects.find((item) => item.id === button.dataset.projectId);
  if (project) {
    openProject(project);
  }
});

searchInput.addEventListener("input", renderProjects);
document.querySelector(".dialog-close").addEventListener("click", () => dialog.close());
dialog.addEventListener("click", (event) => {
  if (event.target === dialog) {
    dialog.close();
  }
});
renderProjects();
initializeLauncher();
