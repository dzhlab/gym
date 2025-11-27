"""Экспортеры данных в различные форматы."""

from pathlib import Path
from typing import Dict, Any
import json


class WordExporter:
    """Экспорт в Word (.docx)."""

    def __init__(self, data: Dict[str, Any]):
        """Инициализация экспортера."""
        self.data = data

    def export(self, output_file: Path):
        """Экспорт в Word файл."""
        try:
            from docx import Document
            from docx.shared import Pt, RGBColor
            from docx.enum.text import WD_ALIGN_PARAGRAPH

            doc = Document()

            # Заголовок
            title = doc.add_heading('Правила художественной гимнастики 2025-2028', 0)
            title.alignment = WD_ALIGN_PARAGRAPH.CENTER

            # Метаданные
            doc.add_heading('Метаданные', 1)
            metadata = self.data.get('metadata', {})
            for key, value in metadata.items():
                p = doc.add_paragraph()
                p.add_run(f'{key}: ').bold = True
                p.add_run(str(value))

            # Правила FIG
            doc.add_heading('Правила FIG', 1)
            fig_rules = self.data.get('fig_rules', {})
            self._add_dict_to_doc(doc, fig_rules)

            # Правила ВФХГ
            doc.add_page_break()
            doc.add_heading('Правила ВФХГ', 1)
            vfhg_rules = self.data.get('vfhg_rules', {})
            self._add_dict_to_doc(doc, vfhg_rules)

            # Сохранение
            doc.save(output_file)
            return str(output_file)

        except ImportError:
            # Fallback to simple text if python-docx not available
            with open(output_file.with_suffix('.txt'), 'w', encoding='utf-8') as f:
                f.write('Правила художественной гимнастики 2025-2028\n\n')
                f.write(json.dumps(self.data, ensure_ascii=False, indent=2))
            return str(output_file.with_suffix('.txt'))

    def _add_dict_to_doc(self, doc, data: Dict[str, Any], level: int = 2):
        """Рекурсивное добавление словаря в документ."""
        for key, value in data.items():
            if isinstance(value, dict):
                doc.add_heading(str(key), level)
                self._add_dict_to_doc(doc, value, level + 1)
            elif isinstance(value, list):
                doc.add_heading(str(key), level)
                for item in value[:10]:  # Ограничение на 10 элементов
                    doc.add_paragraph(str(item), style='List Bullet')
            else:
                p = doc.add_paragraph()
                p.add_run(f'{key}: ').bold = True
                p.add_run(str(value))


class ExcelExporter:
    """Экспорт в Excel (.xlsx)."""

    def __init__(self, data: Dict[str, Any]):
        """Инициализация экспортера."""
        self.data = data

    def export(self, output_file: Path):
        """Экспорт в Excel файл."""
        try:
            import pandas as pd

            with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
                # Метаданные
                metadata_df = pd.DataFrame([self.data.get('metadata', {})])
                metadata_df.to_excel(writer, sheet_name='Metadata', index=False)

                # Стоимость элементов FIG
                letters = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I']
                values = [0.10, 0.20, 0.30, 0.40, 0.50, 0.60, 0.70, 0.80, 0.90]
                difficulty_df = pd.DataFrame({'Letter': letters, 'Value': values})
                difficulty_df.to_excel(writer, sheet_name='Difficulty Values', index=False)

                # Возрастные категории ВФХГ
                vfhg_rules = self.data.get('vfhg_rules', {})
                age_categories = vfhg_rules.get('age_categories', {})
                if age_categories:
                    age_df = pd.DataFrame.from_dict(age_categories, orient='index')
                    age_df.to_excel(writer, sheet_name='Age Categories')

                # Спортивные разряды
                ranks = vfhg_rules.get('rank_requirements', {})
                if ranks:
                    ranks_df = pd.DataFrame.from_dict(ranks, orient='index')
                    ranks_df.to_excel(writer, sheet_name='Ranks')

            return str(output_file)

        except ImportError:
            # Fallback to CSV
            import csv
            csv_file = output_file.with_suffix('.csv')
            with open(csv_file, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(['Key', 'Value'])
                for key, value in self.data.get('metadata', {}).items():
                    writer.writerow([key, value])
            return str(csv_file)


def export_to_word(data: Dict[str, Any], output_file: Path) -> str:
    """Экспорт данных в Word."""
    exporter = WordExporter(data)
    return exporter.export(output_file)


def export_to_excel(data: Dict[str, Any], output_file: Path) -> str:
    """Экспорт данных в Excel."""
    exporter = ExcelExporter(data)
    return exporter.export(output_file)
