-- Pandoc filter: a blockquote that starts with **In the app:** is a pointer into the
-- cryptology app (https://apps.thorwhalen.com/cryptology/). In markdown it stays a plain
-- blockquote, so GitHub shows it well. In a PDF it becomes a light green box (the `appbox`
-- environment, defined in book/latex-header.tex); in HTML a <div class="in-app">.
-- A "Tools from elsewhere" box (written by scripts/book_python.py at the top of a With
-- Python section) is drawn the same way, with the extra HTML class "elsewhere".
--
-- Code and its output look different. In a PDF, a ```python block goes in a shaded box
-- labelled "Python" (`codebox`), and an ```output block (the printed output that
-- scripts/book_python.py pastes under each example) in a white box with a colored left
-- rule labelled "Output" (`outputbox`); both are defined in book/latex-header.tex.
-- In HTML pandoc already writes <div class="sourceCode"><pre class="sourceCode python">
-- and <pre class="output">, which the app styles.

local LEADS = { ["In the app:"] = "", ["Tools from elsewhere"] = "elsewhere" }

local function box_kind(el)
  local first = el.content[1]
  if not first or (first.t ~= "Para" and first.t ~= "Plain") then return nil end
  local strong = first.content[1]
  if not (strong and strong.t == "Strong") then return nil end
  return LEADS[pandoc.utils.stringify(strong)]
end

function BlockQuote(el)
  local kind = box_kind(el)
  if kind == nil then return nil end
  if FORMAT:match("latex") then
    local out = { pandoc.RawBlock("latex", "\\begin{appbox}") }
    for _, b in ipairs(el.content) do table.insert(out, b) end
    table.insert(out, pandoc.RawBlock("latex", "\\end{appbox}"))
    return out
  elseif FORMAT:match("html") then
    local classes = { "in-app" }
    if kind ~= "" then table.insert(classes, kind) end
    return pandoc.Div(el.content, pandoc.Attr("", classes, {}))
  end
  return nil
end

local CODE_BOXES = { python = "codebox", output = "outputbox" }

function CodeBlock(el)
  if not FORMAT:match("latex") then return nil end
  for class, box in pairs(CODE_BOXES) do
    if el.classes:includes(class) then
      return {
        pandoc.RawBlock("latex", "\\begin{" .. box .. "}"),
        el,
        pandoc.RawBlock("latex", "\\end{" .. box .. "}"),
      }
    end
  end
  return nil
end
