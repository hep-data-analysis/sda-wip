-- Pandoc Lua filter: fenced divs become boxes in the PDF.
--   ::: {.roofit}       -> roofitbox
--   ::: {.histfactory}  -> histfactorybox
--   ::: {.note}         -> notebox
--   ::: {.tips}         -> tipsbox
--   ::: {.exercise}     -> exercisebox
-- Other output formats keep the div unchanged.

local boxes = {
  roofit = "roofitbox",
  histfactory = "histfactorybox",
  note = "notebox",
  tips = "tipsbox",
  exercise = "exercisebox",
}

function Div(el)
  if not FORMAT:match("latex") then
    return nil
  end
  for class, env in pairs(boxes) do
    if el.classes:includes(class) then
      local blocks = { pandoc.RawBlock("latex", "\\begin{" .. env .. "}") }
      for _, b in ipairs(el.content) do
        table.insert(blocks, b)
      end
      table.insert(blocks, pandoc.RawBlock("latex", "\\end{" .. env .. "}"))
      return blocks
    end
  end
  return nil
end
