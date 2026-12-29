(() => {
  "use strict";

  const ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";
  const ENGLISH_FREQ = [
    8.17, 1.49, 2.78, 4.25, 12.70, 2.23, 2.02, 6.09, 6.97, 0.15, 0.77, 4.03,
    2.41, 6.75, 7.51, 1.93, 0.10, 5.99, 6.33, 9.06, 2.76, 0.98, 2.36, 0.15,
    1.97, 0.07,
  ];

  const $ = (selector) => document.querySelector(selector);
  const status = $("#status");
  let frequencies = null;

  function setStatus(message, isError = false) {
    status.textContent = message;
    status.classList.toggle("error", isError);
  }

  function validateText(text) {
    if (!text.trim()) throw new Error("Please enter a message first.");
    for (const character of text) {
      if (/\p{L}/u.test(character) && !/^[A-Za-z]$/.test(character)) {
        throw new Error(`Unsupported letter '${character}'. Only English letters A-Z are allowed.`);
      }
    }
    if (!/[A-Za-z]/.test(text)) {
      throw new Error("The message must contain at least one English letter.");
    }
    return text;
  }

  function validateKey(value) {
    const text = value.trim();
    if (!text) throw new Error("Please enter a key (0 to 25).");
    if (!/^[0-9]+$/.test(text)) throw new Error("Key must be a whole number from 0 to 25.");
    const key = Number(text);
    if (key > 25) throw new Error("Key is out of range. Use a number from 0 to 25.");
    return key;
  }

  function shiftCharacter(character, shift) {
    if (!/^[A-Za-z]$/.test(character)) return character;
    const base = character === character.toUpperCase() ? 65 : 97;
    return String.fromCharCode(((character.charCodeAt(0) - base + shift) % 26 + 26) % 26 + base);
  }

  function transform(text, key) {
    return Array.from(text, (character) => shiftCharacter(character, key)).join("");
  }

  function letterCounts(text) {
    const counts = Array(26).fill(0);
    for (const character of text.toUpperCase()) {
      const index = ALPHABET.indexOf(character);
      if (index >= 0) counts[index] += 1;
    }
    return counts;
  }

  function letterFrequencies(text) {
    const counts = letterCounts(text);
    const total = counts.reduce((sum, count) => sum + count, 0);
    return counts.map((count) => (total ? 100 * count / total : 0));
  }

  function chiSquared(text) {
    const counts = letterCounts(text);
    const total = counts.reduce((sum, count) => sum + count, 0);
    if (!total) return Infinity;
    return counts.reduce((score, observed, index) => {
      const expected = total * ENGLISH_FREQ[index] / 100;
      return score + ((observed - expected) ** 2) / expected;
    }, 0);
  }

  function showSteps(text, key, mode) {
    const sign = mode === "encrypt" ? "+" : "-";
    const letters = Array.from(text).filter((character) => /^[A-Za-z]$/.test(character));
    const lines = letters.slice(0, 60).map((character) => {
      const position = ALPHABET.indexOf(character.toUpperCase());
      const result = (position + (mode === "encrypt" ? key : -key) + 26) % 26;
      return `${character.toUpperCase()} (${String(position).padStart(2)}) : (${String(position).padStart(2)} ${sign} ${String(key).padStart(2)}) mod 26 = ${String(result).padStart(2)} -> ${ALPHABET[result]}`;
    });
    if (letters.length > 60) lines.push(`... ${letters.length - 60} more letters processed the same way`);
    $("#steps-text").value = lines.join("\n");
  }

  function runCipher(mode) {
    try {
      const text = validateText($("#input-text").value);
      const key = validateKey($("#key").value);
      const shift = mode === "encrypt" ? key : -key;
      $("#output-text").value = transform(text, shift);
      showSteps(text, key, mode);
      setStatus(`${mode === "encrypt" ? "Encryption" : "Decryption"} done with key ${key}.`);
    } catch (error) {
      $("#output-text").value = "";
      $("#steps-text").value = "";
      setStatus(error.message, true);
    }
  }

  function runAttack() {
    const resultsBody = $("#results");
    resultsBody.replaceChildren();
    $("#best-guess").textContent = "";
    try {
      const text = validateText($("#cipher-text").value);
      const results = Array.from({ length: 26 }, (_, key) => {
        const candidate = transform(text, -key);
        return { key, candidate, score: chiSquared(candidate) };
      });
      const best = results.reduce((current, result) => result.score < current.score ? result : current);

      for (const result of results) {
        const row = document.createElement("tr");
        if (result.key === best.key) row.classList.add("best");
        const keyCell = document.createElement("td");
        keyCell.className = "key-cell";
        keyCell.textContent = result.key;
        const scoreCell = document.createElement("td");
        scoreCell.className = "score-cell";
        scoreCell.textContent = result.score.toFixed(1);
        const candidateCell = document.createElement("td");
        candidateCell.className = "candidate-cell";
        candidateCell.textContent = result.candidate.replace(/\n/g, " ");
        row.append(keyCell, scoreCell, candidateCell);
        resultsBody.append(row);
      }

      $("#best-guess").textContent = `Most likely key: ${best.key} (highlighted)`;
      frequencies = letterFrequencies(text);
      drawChart();
      const letters = letterCounts(text).reduce((sum, count) => sum + count, 0);
      setStatus(letters < 20
        ? "Short text: the guess may be wrong; check all rows."
        : "All 26 shifts shown. Read the highlighted row to confirm.");
    } catch (error) {
      frequencies = null;
      drawChart();
      setStatus(error.message, true);
    }
  }

  function drawChart() {
    const canvas = $("#chart");
    const context = canvas.getContext("2d");
    const rect = canvas.getBoundingClientRect();
    const scaleFactor = window.devicePixelRatio || 1;
    canvas.width = Math.max(1, Math.floor(rect.width * scaleFactor));
    canvas.height = Math.max(1, Math.floor(rect.height * scaleFactor));
    context.scale(scaleFactor, scaleFactor);
    const width = rect.width;
    const height = rect.height;
    context.clearRect(0, 0, width, height);

    if (!frequencies) {
      $("#chart-hint").textContent = "Run cryptanalysis to generate the frequency profile.";
      return;
    }
    $("#chart-hint").textContent = "";

    const left = 40;
    const right = width - 12;
    const top = 14;
    const bottom = height - 31;
    const peak = Math.max(15, Math.ceil(Math.max(...frequencies, ...ENGLISH_FREQ) / 5) * 5);
    const scale = (bottom - top) / peak;
    const slot = (right - left) / 26;

    context.font = "11px Segoe UI, sans-serif";
    context.textAlign = "right";
    context.textBaseline = "middle";
    for (let value = 0; value <= peak; value += 5) {
      const y = bottom - value * scale;
      context.strokeStyle = "#293250";
      context.lineWidth = 1;
      context.beginPath();
      context.moveTo(left, y);
      context.lineTo(right, y);
      context.stroke();
      context.fillStyle = "#7e89a5";
      context.fillText(String(value), left - 8, y);
    }

    for (let index = 0; index < 26; index += 1) {
      const x = left + index * slot;
      const userHeight = frequencies[index] * scale;
      const englishHeight = ENGLISH_FREQ[index] * scale;
      const barWidth = Math.max(2, slot * .34);
      context.fillStyle = "#929fff";
      context.fillRect(x + slot * .09, bottom - userHeight, barWidth, userHeight);
      context.fillStyle = "#69758e";
      context.fillRect(x + slot * .55, bottom - englishHeight, barWidth, englishHeight);
      context.fillStyle = "#a3acc0";
      context.textAlign = "center";
      context.textBaseline = "top";
      context.fillText(ALPHABET[index], x + slot / 2, bottom + 9);
    }
  }

  function showPanel(name) {
    document.querySelectorAll(".tab").forEach((tab) => {
      const selected = tab.dataset.panel === name;
      tab.classList.toggle("active", selected);
      tab.setAttribute("aria-selected", String(selected));
      tab.tabIndex = selected ? 0 : -1;
    });
    document.querySelectorAll(".view").forEach((panel) => {
      const selected = panel.id === `panel-${name}`;
      panel.classList.toggle("active", selected);
      panel.hidden = !selected;
    });
    if (name === "frequency") requestAnimationFrame(drawChart);
  }

  document.querySelectorAll(".tab").forEach((tab) => {
    tab.addEventListener("click", () => showPanel(tab.dataset.panel));
  });
  $("#encrypt").addEventListener("click", () => runCipher("encrypt"));
  $("#decrypt").addEventListener("click", () => runCipher("decrypt"));
  $("#run-attack").addEventListener("click", runAttack);
  $("#open-file").addEventListener("click", () => $("#file-input").click());
  $("#file-input").addEventListener("change", async (event) => {
    const [file] = event.target.files;
    if (!file) return;
    try {
      $("#input-text").value = await file.text();
      setStatus("File loaded.");
    } catch {
      setStatus("Could not read the file. Choose a UTF-8 text file.", true);
    }
    event.target.value = "";
  });
  $("#save-output").addEventListener("click", () => {
    const output = $("#output-text").value;
    if (!output) {
      setStatus("There is no output to save yet.", true);
      return;
    }
    const url = URL.createObjectURL(new Blob([output], { type: "text/plain;charset=utf-8" }));
    const anchor = document.createElement("a");
    anchor.href = url;
    anchor.download = "caesar-output.txt";
    anchor.click();
    URL.revokeObjectURL(url);
    setStatus("Output saved.");
  });
  $("#send-to-attack").addEventListener("click", () => {
    if (!$("#output-text").value) {
      setStatus("There is no output to send yet.", true);
      return;
    }
    $("#cipher-text").value = $("#output-text").value;
    showPanel("attack");
    setStatus("Output sent to cryptanalysis.");
  });
  $("#clear").addEventListener("click", () => {
    $("#input-text").value = "";
    $("#output-text").value = "";
    $("#steps-text").value = "";
    setStatus("Cleared.");
  });
  window.addEventListener("resize", () => {
    if (!$("#panel-frequency").hidden) drawChart();
  });
})();
