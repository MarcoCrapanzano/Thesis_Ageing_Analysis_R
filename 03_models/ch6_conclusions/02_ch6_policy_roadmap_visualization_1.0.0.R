# ==============================================================================
# Chapter 6: Integrated Policy Roadmap Visualization (600-DPI R/ragg)
# Script: 03_models/ch6_conclusions/02_ch6_policy_roadmap_visualization_1.0.0.R
# Author: Marco Crapanzano
# ==============================================================================

required_pkgs <- c("dplyr", "ggplot2", "tibble")
missing_pkgs <- required_pkgs[!vapply(required_pkgs, requireNamespace, logical(1), quietly = TRUE)]
if (length(missing_pkgs) > 0) {
  stop("Missing required packages: ", paste(missing_pkgs, collapse = ", "), call. = FALSE)
}

library(dplyr)
library(ggplot2)
library(tibble)

source("03_models/wb_style_theme.R")
FONT_FAMILY <- register_project_fonts_r(getwd())

DIR_OUTPUTS <- "04_outputs/ch6_conclusions"
dir.create(DIR_OUTPUTS, recursive = TRUE, showWarnings = FALSE)

pillars <- c(
  "Age-Tech Scaling",
  "Workforce Retention & Wellbeing",
  "Fiscal Stabilization"
)

horizons <- c(
  "Short-Term\n(1–2 Years)",
  "Medium-Term\n(3–5 Years)",
  "Long-Term\n(5–10 Years)"
)

roadmap_df <- tribble(
  ~pillar,                           ~horizon,                      ~action_title,                         ~action_detail,
  "Fiscal Stabilization",            "Short-Term\n(1–2 Years)",     "Spending Quality & Growth Focus",     "Prioritize growth-enhancing outlays;\nlink fiscal reviews to output & health",
  "Fiscal Stabilization",            "Medium-Term\n(3–5 Years)",    "Tax-Benefit & Retention Alignment",   "Broaden contribution base via 55–64\nretention; curb early-exit spillovers",
  "Fiscal Stabilization",            "Long-Term\n(5–10 Years)",     "Sustained TFP & Debt Headroom",       "Lower 30–70 NCD burden & lift TFP\nto anchor debt dynamics & welfare",
  "Workforce Retention & Wellbeing", "Short-Term\n(1–2 Years)",     "Targeted Reskilling & Ergonomics",    "Co-financed 55–64 training & job-strain\nrelief in high-ageing / care roles",
  "Workforce Retention & Wellbeing", "Medium-Term\n(3–5 Years)",    "Phased Transitions & Care Staffing",  "Gradual retirement pathways, nursing\nretention & regional gap closure",
  "Workforce Retention & Wellbeing", "Long-Term\n(5–10 Years)",     "Life-Course Health & Active Ageing",  "Preventive health & lifelong learning\nfor sustainable late-career work",
  "Age-Tech Scaling",                "Short-Term\n(1–2 Years)",     "Applied Digital & AI Upskilling",     "Practical digital skills for ages 55–74\nto narrow generational skill gaps",
  "Age-Tech Scaling",                "Medium-Term\n(3–5 Years)",    "Workflow-Aligned Health & SME Tech",  "Telehealth, clinical workflow tools &\ntargeted SME digital adoption",
  "Age-Tech Scaling",                "Long-Term\n(5–10 Years)",     "Inclusive Innovation & Diffusion",    "Scale EU digital/health innovation so\nAI complements mature labor"
) %>%
  dplyr::mutate(
    pillar_f   = factor(pillar, levels = pillars),
    horizon_f  = factor(horizon, levels = horizons),
    horizon_x  = as.numeric(horizon_f),
    accent_col = case_when(
      pillar == "Fiscal Stabilization"            ~ WB_COLORS$eu_oecd,
      pillar == "Workforce Retention & Wellbeing" ~ WB_COLORS$italy,
      TRUE                                        ~ WB_COLORS$oecd_only
    )
  )

p6_roadmap <- ggplot(roadmap_df, aes(x = horizon_x, y = pillar_f)) +
  geom_tile(
    fill = "#F8FAFC",
    color = WB_COLORS$axis_gray,
    linewidth = 0.6,
    width = 0.92,
    height = 0.84
  ) +
  geom_tile(
    aes(x = horizon_x - 0.445, fill = I(accent_col)),
    width = 0.03,
    height = 0.84,
    show.legend = FALSE
  ) +
  geom_text(
    aes(label = action_title),
    family = FONT_FAMILY,
    fontface = "bold",
    size = 3.1,
    color = WB_COLORS$text_dark,
    nudge_y = 0.16,
    hjust = 0.5
  ) +
  geom_text(
    aes(label = action_detail),
    family = FONT_FAMILY,
    size = 2.65,
    color = WB_COLORS$text_muted,
    nudge_y = -0.11,
    hjust = 0.5,
    lineheight = 1.15
  ) +
  scale_x_continuous(
    breaks = seq_along(horizons),
    labels = horizons,
    expand = expansion(mult = 0.03)
  ) +
  scale_y_discrete() +
  labs(
    title    = "Integrated Policy & Implementation Roadmap (6.1–6.3)",
    subtitle = "Multi-horizon sequencing across fiscal stabilization, workforce retention, and age-tech scaling",
    x        = "Implementation Horizon",
    y        = NULL,
    caption  = wb_source_caption("thesis synthesis aligned with empirical findings (Ch. 2–5) and Draghi (2024) competitiveness agenda", "2026–2036")
  ) +
  theme_wb(base_family = FONT_FAMILY, grid_axis = "none") +
  theme(
    panel.grid = element_blank(),
    axis.text.y = element_text(face = "bold", size = 10, color = WB_COLORS$text_dark),
    axis.text.x = element_text(face = "bold", size = 10, color = WB_COLORS$text_dark)
  )

save_wb_plot(
  p6_roadmap,
  file.path(DIR_OUTPUTS, "fig_ch6_integrated_policy_roadmap.png"),
  width = 12.0,
  height = 7.2
)

message("SUCCESS: Rendered fig_ch6_integrated_policy_roadmap.png at 600 DPI.")