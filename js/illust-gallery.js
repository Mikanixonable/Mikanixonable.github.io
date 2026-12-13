(function (global) {
  "use strict";

  function parseCSV(text) {
    const rows = [];
    let row = [];
    let value = "";
    let inQuotes = false;

    for (let i = 0; i < text.length; i++) {
      const char = text[i];

      if (inQuotes) {
        if (char === '"') {
          if (text[i + 1] === '"') {
            value += '"';
            i++;
          } else {
            inQuotes = false;
          }
        } else {
          value += char;
        }
        continue;
      }

      if (char === '"' && value === "") {
        inQuotes = true;
      } else if (char === ",") {
        row.push(value);
        value = "";
      } else if (char === "\n") {
        row.push(value);
        rows.push(row);
        row = [];
        value = "";
      } else if (char !== "\r") {
        value += char;
      }
    }

    if (value !== "" || row.length > 0) {
      row.push(value);
      rows.push(row);
    }

    return rows.filter((cells) => cells.some((cell) => cell !== ""));
  }

  function toNumber(value) {
    if (value === undefined || value === null || String(value).trim() === "") return null;
    const number = Number(value);
    return Number.isFinite(number) ? number : null;
  }

  function splitTags(value) {
    if (!value) return [];
    return value.split(",").map((tag) => tag.trim()).filter(Boolean);
  }

  function parseColorList(value) {
    const matches = String(value || "").match(/#[0-9a-fA-F]{6}/g);
    return matches ? matches.map((color) => color.toLowerCase()) : [];
  }

  function parseFloatList(value) {
    const matches = String(value || "").match(/\d*\.?\d+(?:e[+-]?\d+)?/gi);
    if (!matches) return [];
    return matches.map(Number).filter(Number.isFinite);
  }

  function parseDateValue(value) {
    const match = String(value || "").match(/(\d{4})[-/:年](\d{1,2})[-/:月](\d{1,2})/);
    if (!match) return null;
    const year = Number(match[1]);
    const month = Number(match[2]);
    const day = Number(match[3]);
    if (month < 1 || month > 12 || day < 1 || day > 31) return null;
    return new Date(year, month - 1, day).getTime();
  }

  function normalizeIllustration(row) {
    const numText = (row.num || "").trim();
    const num = toNumber(numText);
    const width = toNumber(row.width);
    const height = toNumber(row.height);
    const size = toNumber(row.size);

    return {
      num,
      numText,
      width,
      height,
      size,
      title: row.title || "",
      date: row.date || "",
      twitterDate: row.twitterDate || "",
      fileCreatedAt: row.fileCreatedAt || "",
      tags: splitTags(row.tags || ""),
      description: row.description || "",
      twitter: row.twitter || "",
      colors: parseColorList(row.color),
      colorRates: parseFloatList(row.colorRate),
      hasImage: width > 0 && height > 0 && size > 0
    };
  }

  function normalizeRows(rows) {
    if (rows.length === 0) return [];
    const headers = rows[0];

    return rows.slice(1).map((cells) => {
      const row = {};
      headers.forEach((header, index) => {
        row[header] = cells[index] || "";
      });
      return normalizeIllustration(row);
    }).filter((item) => item.num !== null && item.numText !== "");
  }

  async function load(url) {
    const response = await fetch(url);
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const binary = await response.arrayBuffer();
    const text = new TextDecoder("shift-jis").decode(binary);
    return normalizeRows(parseCSV(text));
  }

  function hasImage(item) {
    return item.hasImage;
  }

  function chooseRandom(items, excludeNum) {
    if (items.length === 0) return null;
    const candidates = items.filter((item) => item.num !== excludeNum);
    const pool = candidates.length > 0 ? candidates : items;
    return pool[Math.floor(Math.random() * pool.length)];
  }

  function collectTags(items) {
    const counts = new Map();
    items.forEach((item) => {
      item.tags.forEach((tag) => {
        counts.set(tag, (counts.get(tag) || 0) + 1);
      });
    });

    return Array.from(counts, ([tag, count]) => ({ tag, count }))
      .sort((a, b) => b.count - a.count || a.tag.localeCompare(b.tag, "ja"));
  }

  function fillTagSelect(select, items, allLabel = "すべてのタグ") {
    const allOption = document.createElement("option");
    allOption.value = "";
    allOption.textContent = allLabel;
    select.replaceChildren(allOption);

    const tags = collectTags(items);
    tags.forEach(({ tag, count }) => {
      const option = document.createElement("option");
      option.value = tag;
      option.textContent = `${tag} (${count})`;
      select.appendChild(option);
    });
    return tags;
  }

  function filterByTag(items, tag, excludedNums) {
    const excluded = excludedNums instanceof Set ? excludedNums : new Set(excludedNums || []);
    return items.filter((item) => {
      return !excluded.has(item.num) && (!tag || item.tags.includes(tag));
    });
  }

  function imagePath(item, base = "illusts/") {
    return `${base}${encodeURIComponent(item.numText)}.png`;
  }

  function thumbnailPath(item, base = "illusts/s/") {
    return `${base}${encodeURIComponent(item.numText)}.webp`;
  }

  function getDateInfo(item) {
    if (item.date) return { value: item.date, label: "date", time: parseDateValue(item.date) };
    if (item.twitterDate) return { value: item.twitterDate, label: "twitter date", time: parseDateValue(item.twitterDate) };
    if (item.fileCreatedAt) return { value: item.fileCreatedAt, label: "file date", time: parseDateValue(item.fileCreatedAt) };
    return { value: "", label: "date", time: null };
  }

  global.IllustGallery = {
    parseCSV,
    normalizeRows,
    load,
    hasImage,
    chooseRandom,
    collectTags,
    fillTagSelect,
    filterByTag,
    imagePath,
    thumbnailPath,
    getDateInfo,
    parseColorList,
    parseFloatList,
    parseDateValue
  };
})(window);
