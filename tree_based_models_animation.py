import math
from pathlib import Path
from typing import Dict, List
from PIL import Image, ImageDraw, ImageFont


class TreeBasedModelsAnimation:
    def __init__(self) -> None:
        self.base_width = 720
        self.base_height = 1280
        self.margin = 64
        self.background_color = "#050B1A"
        self.panel_color = "#0E1A33"
        self.panel_alt = "#13254B"
        self.accent = "#3B82F6"
        self.accent_secondary = "#38BDF8"
        self.accent_tertiary = "#10B981"
        self.accent_warning = "#F59E0B"
        self.text_primary = "#F8FAFC"
        self.text_muted = "#A5B4CC"
        self.watermark_text = "Devansh: Chocolate Milk Cult Leader"
        self.output_dir = Path(__file__).parent / "tree_based_models"
        self.frames_dir = self.output_dir / "frames"
        self.gif_path = self.output_dir / "tree_based_models.gif"
        self.fps = 2
        self.slide_durations = [4, 10, 12, 12, 12, 10]
        self.fonts = self._load_fonts()
        self.slides = self._build_slides()

    def _load_fonts(self) -> Dict[str, ImageFont.FreeTypeFont]:
        regular_candidates = [
            "C:/Windows/Fonts/arial.ttf",
            "/System/Library/Fonts/SFProDisplay-Regular.otf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        ]
        bold_candidates = [
            "C:/Windows/Fonts/arialbd.ttf",
            "/System/Library/Fonts/SFProDisplay-Bold.otf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        ]
        semi_bold_candidates = [
            "C:/Windows/Fonts/arialbd.ttf",
            "/System/Library/Fonts/SFProDisplay-Semibold.otf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        ]

        def load_font(paths: List[str], size: int) -> ImageFont.FreeTypeFont:
            for candidate in paths:
                if Path(candidate).exists():
                    return ImageFont.truetype(candidate, size)
            return ImageFont.load_default()

        return {
            "tag": load_font(semi_bold_candidates, 24),
            "title": load_font(bold_candidates, 52),
            "subtitle": load_font(regular_candidates, 28),
            "card_title": load_font(bold_candidates, 30),
            "body": load_font(regular_candidates, 26),
            "stat": load_font(bold_candidates, 68),
            "footer": load_font(regular_candidates, 24),
            "progress": load_font(semi_bold_candidates, 24),
            "watermark": load_font(regular_candidates, 24),
        }

    def _build_slides(self) -> List[Dict]:
        article_ref = 'Read more: "Why Tree-Based Models Beat Deep Learning" by Devansh on Substack'
        return [
            {
                "tag": "MACHINE LEARNING",
                "title": "Why Tree-Based Models Beat Deep Learning",
                "subtitle": "The counterintuitive truth about tabular data and neural networks",
                "cards": [
                    {
                        "title": "The Paradox",
                        "lines": [
                            "Despite billion-parameter models dominating headlines, tree-based models (Random Forests, XGBoost) consistently outperform deep learning on tabular data.",
                        ],
                    },
                    {
                        "title": "Key Insight",
                        "lines": [
                            "Neural networks aren't universally superior. Understanding their weaknesses helps you choose the RIGHT tool for your problem.",
                        ],
                    },
                ],
                "footer": article_ref,
            },
            {
                "tag": "THE EVIDENCE",
                "title": "Trees Dominate on Tabular Data",
                "subtitle": "Benchmark results across 15 classification and 19 regression datasets:",
                "cards": [
                    {
                        "title": "Classification Tasks",
                        "lines": [
                            "RandomForest and XGBoost consistently achieve 85-95% normalized test accuracy.",
                            "Neural networks (MLPs, ResNets, Transformers) lag behind at 60-80% accuracy.",
                        ],
                    },
                    {
                        "title": "Regression Tasks",
                        "lines": [
                            "Tree-based models achieve 90-95% normalized R² scores.",
                            "Deep learning models struggle, often below 80% performance.",
                        ],
                    },
                    {
                        "title": "The Gap Persists",
                        "lines": [
                            "Even with extensive hyperparameter tuning (100+ iterations), neural networks can't close the performance gap.",
                        ],
                    },
                ],
                "footer": "Research tested on medium-sized datasets with numerical features.",
            },
            {
                "tag": "REASON 1",
                "title": "Neural Nets Are Biased to Overly Smooth Solutions",
                "subtitle": "Deep learning struggles with irregular, non-smooth decision boundaries:",
                "cards": [
                    {
                        "title": "The Problem",
                        "lines": [
                            "Neural networks rely on gradient descent, which requires SMOOTH, DIFFERENTIABLE functions.",
                            "Tabular data often has IRREGULAR, JAGGED patterns that can't be easily differentiated.",
                        ],
                    },
                    {
                        "title": "Decision Boundaries",
                        "lines": [
                            "Random Forests: Create SHARP, PRECISE decision boundaries that fit irregular patterns.",
                            "Neural Networks: Generate SMOOTH, CURVED boundaries that miss important details.",
                        ],
                    },
                    {
                        "title": "Why This Matters",
                        "lines": [
                            "On electricity dataset: RF learned irregular date patterns with 85% accuracy. MLP's smooth boundaries only achieved 80%.",
                            "Tree-based models excel at capturing complex, non-linear relationships without smoothing.",
                        ],
                    },
                ],
                "footer": "Gradients assume smoothness - a fundamental limitation for tabular data.",
            },
            {
                "tag": "REASON 2",
                "title": "Uninformative Features Hurt Neural Networks More",
                "subtitle": "Tree-based models are naturally robust to irrelevant features:",
                "cards": [
                    {
                        "title": "Adding Random Features",
                        "lines": [
                            "When researchers added uninformative features, neural networks suffered SHARP performance drops.",
                            "ResNets especially vulnerable: 90% → 60% accuracy with random features added.",
                            "Tree-based models stayed resilient: minimal performance degradation.",
                        ],
                    },
                    {
                        "title": "Removing Features",
                        "lines": [
                            "Removing low-importance features REDUCED the gap between models.",
                            "This proves trees' advantage comes from better handling of noisy, irrelevant data.",
                        ],
                    },
                    {
                        "title": "Why Trees Win",
                        "lines": [
                            "Decision trees use Information Gain and Entropy to select ONLY the most informative features at each split.",
                            "Neural networks mix all features through layers, diluting signal with noise.",
                        ],
                    },
                ],
                "footer": "Feature selection is built into trees - neural nets must learn it.",
            },
            {
                "tag": "REASON 3",
                "title": "Rotation Invariance: A Hidden Weakness",
                "subtitle": "Neural networks' rotation invariance actually HURTS on tabular data:",
                "cards": [
                    {
                        "title": "What Is Rotation Invariance?",
                        "lines": [
                            "Neural networks learn SHAPES and PATTERNS that remain valid when data is rotated.",
                            "Great for images (a cat rotated is still a cat), but PROBLEMATIC for tabular features.",
                        ],
                    },
                    {
                        "title": "The Problem",
                        "lines": [
                            "Tabular data has a NATURAL BASIS - features have specific meanings and relationships.",
                            "Rotating/mixing features destroys their semantic meaning (e.g., mixing 'age' and 'income' creates meaningless combinations).",
                        ],
                    },
                    {
                        "title": "Research Findings",
                        "lines": [
                            "After rotation: ResNets MAINTAINED performance (rotation invariant).",
                            "After rotation: Tree models LOST performance (not rotation invariant).",
                            "On ORIGINAL data: Trees beat ResNets by 15-20% because they preserve feature semantics.",
                        ],
                    },
                ],
                "footer": "Invariance to rotation means mixing features with different statistical properties.",
            },
            {
                "tag": "TAKEAWAYS",
                "title": "Choosing the Right Tool for Your Data",
                "subtitle": "Practical guidance for ML practitioners:",
                "cards": [
                    {
                        "title": "Use Tree-Based Models When:",
                        "lines": [
                            "Working with TABULAR DATA with clear feature semantics.",
                            "Data has IRREGULAR PATTERNS or non-smooth relationships.",
                            "Dataset contains MANY FEATURES, some potentially irrelevant.",
                            "You need FAST TRAINING and easier hyperparameter tuning.",
                        ],
                    },
                    {
                        "title": "Use Neural Networks When:",
                        "lines": [
                            "Working with IMAGES, TEXT, or AUDIO (unstructured data).",
                            "Features benefit from learned representations and mixing.",
                            "You have MASSIVE DATASETS where deep learning scales better.",
                        ],
                    },
                    {
                        "title": "Core Principle",
                        "lines": [
                            "BUILD A DIVERSE TOOLKIT. No single model dominates all domains.",
                            "Understanding model biases helps you solve problems effectively and efficiently.",
                        ],
                    },
                ],
                "footer": article_ref,
            },
        ]

    def build(self) -> None:
        self._prepare_dirs()
        rendered = self._render_all_slides()
        self._save_frames(rendered)
        self._create_gif()

    def _prepare_dirs(self) -> None:
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.frames_dir.mkdir(parents=True, exist_ok=True)
        for existing in self.frames_dir.glob("*.png"):
            existing.unlink()

    def _render_all_slides(self) -> List[Dict]:
        rendered = []
        total = len(self.slides)
        for idx, slide in enumerate(self.slides, start=1):
            image = self._render_slide(idx, total, slide)
            rendered.append({"index": idx, "image": image})
        return rendered

    def _save_frames(self, rendered: List[Dict]) -> None:
        for item in sorted(rendered, key=lambda x: x["index"], reverse=True):
            frame_path = self.frames_dir / f"slide{item['index']:02d}.png"
            item["image"].save(frame_path)

    def _create_gif(self) -> None:
        frame_paths = [self.frames_dir / f"slide{i:02d}.png" for i in range(1, len(self.slides) + 1)]
        frames: List[Image.Image] = []
        durations: List[int] = []
        frame_duration = int(1000 / self.fps)
        for path, duration in zip(frame_paths, self.slide_durations):
            with Image.open(path) as img:
                base = img.convert("RGB")
                repeat = max(1, int(round(duration * self.fps)))
                for _ in range(repeat):
                    frames.append(base.copy())
                    durations.append(frame_duration)
        if not frames:
            return
        frames[0].save(
            self.gif_path,
            save_all=True,
            append_images=frames[1:],
            duration=durations,
            loop=0,
            disposal=2,
        )

    def _render_slide(self, index: int, total: int, slide: Dict) -> Image.Image:
        img = Image.new("RGB", (self.base_width, self.base_height), self.background_color)
        draw = ImageDraw.Draw(img)
        y_cursor = self._draw_tag(draw, slide.get("tag", "")) + 32
        y_cursor = self._draw_title(draw, slide.get("title", ""), y_cursor) + 12
        subtitle = slide.get("subtitle")
        if subtitle:
            y_cursor = self._draw_subtitle(draw, subtitle, y_cursor) + 32
        card_area_bottom = self.base_height - self.margin - 120
        for card in slide.get("cards", []):
            y_cursor = self._draw_card(draw, y_cursor, card, card_area_bottom)
        footer = slide.get("footer")
        if footer:
            self._draw_footer(draw, footer)
        self._draw_progress(draw, index, total)
        self._draw_watermark(draw)
        return img

    def _draw_tag(self, draw: ImageDraw.ImageDraw, text: str) -> int:
        text = text.upper()
        font = self.fonts["tag"]
        if not text:
            return self.margin
        padding_x = 22
        padding_y = 12
        text_width = font.getlength(text)
        text_height = self._line_height(font)
        x0 = self.margin
        y0 = self.margin
        x1 = x0 + text_width + padding_x * 2
        y1 = y0 + text_height + padding_y * 2
        draw.rounded_rectangle([x0, y0, x1, y1], radius=16, fill=self.accent)
        draw.text((x0 + padding_x, y0 + padding_y), text, font=font, fill=self.background_color)
        return y1

    def _draw_title(self, draw: ImageDraw.ImageDraw, text: str, top: int) -> int:
        font = self.fonts["title"]
        max_width = self.base_width - 2 * self.margin
        lines = self._wrap_text(text, font, max_width)
        y = top
        for line in lines:
            draw.text((self.margin, y), line, font=font, fill=self.text_primary)
            y += self._line_height(font) + 2
        return y

    def _draw_subtitle(self, draw: ImageDraw.ImageDraw, text: str, top: int) -> int:
        font = self.fonts["subtitle"]
        max_width = self.base_width - 2 * self.margin
        lines = self._wrap_text(text, font, max_width)
        y = top
        for line in lines:
            draw.text((self.margin, y), line, font=font, fill=self.text_muted)
            y += self._line_height(font) + 2
        return y

    def _draw_card(self, draw: ImageDraw.ImageDraw, top: int, card: Dict, area_bottom: int) -> int:
        padding = 32
        x0 = self.margin
        x1 = self.base_width - self.margin
        max_width = x1 - x0 - padding * 2
        heading_font = self.fonts["card_title"]
        body_font = self.fonts["body"]
        stat_font = self.fonts["stat"]
        heading_lines = self._wrap_text(card.get("title", ""), heading_font, max_width) if card.get("title") else []
        body_lines = []
        for text in card.get("lines", []):
            for line in self._wrap_text(text, body_font, max_width):
                body_lines.append(("body", line))
        if card.get("stat"):
            body_lines.insert(0, ("stat", card["stat"]))
            if card.get("title"):
                body_lines.insert(1, ("body", card.get("title", "")))
                heading_lines = []
        card_height = padding * 2
        if heading_lines:
            card_height += len(heading_lines) * (self._line_height(heading_font) + 4)
        if heading_lines and body_lines:
            card_height += 12
        for kind, _ in body_lines:
            font = stat_font if kind == "stat" else body_font
            card_height += self._line_height(font) + 3
        card_height -= 3
        y0 = top
        y1 = y0 + card_height
        if y1 > area_bottom:
            y0 = area_bottom - card_height
            y1 = area_bottom
        panel_color = self.panel_color if not card.get("highlight") else self.panel_alt
        draw.rounded_rectangle([x0, y0, x1, y1], radius=24, fill=panel_color)
        draw.rounded_rectangle([x0, y0, x0 + 8, y1], radius=4, fill=self.accent)
        y = y0 + padding
        for line in heading_lines:
            draw.text((x0 + padding, y), line, font=heading_font, fill=self.text_primary)
            y += self._line_height(heading_font) + 4
        if heading_lines and body_lines:
            y += 6
        for kind, text in body_lines:
            if kind == "stat":
                draw.text((x0 + padding, y), text, font=stat_font, fill=self.accent_secondary)
                y += self._line_height(stat_font) + 4
            else:
                draw.text((x0 + padding, y), text, font=body_font, fill=self.text_primary)
                y += self._line_height(body_font) + 3
        return y1 + 24

    def _draw_footer(self, draw: ImageDraw.ImageDraw, text: str) -> None:
        font = self.fonts["footer"]
        max_width = self.base_width - 2 * self.margin
        lines = self._wrap_text(text, font, max_width)
        y = self.base_height - self.margin - 80
        for line in lines:
            draw.text((self.margin, y), line, font=font, fill=self.text_muted)
            y += self._line_height(font) + 2

    def _draw_progress(self, draw: ImageDraw.ImageDraw, index: int, total: int) -> None:
        font = self.fonts["progress"]
        caption = f"Slide {index}/{total}"
        text_width = font.getlength(caption)
        x = self.base_width - self.margin - text_width
        y = self.margin + 6
        draw.text((x, y), caption, font=font, fill=self.text_muted)
        bar_width = 180
        bar_height = 6
        spacing = 5
        segment_width = (bar_width - (total - 1) * spacing) / total
        bar_x0 = self.base_width - self.margin - bar_width
        bar_y0 = y + self._line_height(font) + 6
        for i in range(total):
            x0 = bar_x0 + i * (segment_width + spacing)
            x1 = x0 + segment_width
            color = self.accent if i < index else self.panel_alt
            draw.rounded_rectangle([x0, bar_y0, x1, bar_y0 + bar_height], radius=3, fill=color)

    def _draw_watermark(self, draw: ImageDraw.ImageDraw) -> None:
        font = self.fonts["watermark"]
        text_width = font.getlength(self.watermark_text)
        x = (self.base_width - text_width) / 2
        y = self.base_height - self.margin - 24
        draw.text((x, y), self.watermark_text, font=font, fill=self.text_muted)

    def _wrap_text(self, text: str, font: ImageFont.FreeTypeFont, max_width: int) -> List[str]:
        if not text:
            return []
        words = text.split()
        lines: List[str] = []
        current = ""
        for word in words:
            test = word if not current else f"{current} {word}"
            if font.getlength(test) <= max_width:
                current = test
            else:
                if current:
                    lines.append(current)
                current = word
        if current:
            lines.append(current)
        return lines

    def _line_height(self, font: ImageFont.FreeTypeFont) -> int:
        bbox = font.getbbox("Ag")
        return bbox[3] - bbox[1]


if __name__ == "__main__":
    TreeBasedModelsAnimation().build()
