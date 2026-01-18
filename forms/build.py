from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, FieldList, FormField, SelectField, DateTimeField
from wtforms.validators import DataRequired, Optional


class PartForm(FlaskForm):
    muzzle_device = StringField('Дульный тормоз', validators=[Optional()])
    pistol_grip = StringField('Пистолетная рукоять', validators=[Optional()])
    stock = StringField('Приклад', validators=[Optional()])
    sights = StringField('Прицелы', validators=[Optional()])
    handguard = StringField('Цевьё', validators=[Optional()])


class StatsForm(FlaskForm):
    ergo = IntegerField('Эргономика', validators=[Optional()])
    recoil = IntegerField('Отдача', validators=[Optional()])
    accuracy = IntegerField('Точность', validators=[Optional()])


class WeaponBuildForm(FlaskForm):
    name = StringField('Название сборки', validators=[DataRequired()])
    base = StringField('База оружия', validators=[DataRequired()])

    parts = FormField(PartForm)

    stats = FormField(StatsForm)

    tags = FieldList(StringField('Тег'), min_entries=0)

    image = StringField('Изображение', validators=[Optional()])


"""
MultiDict([('name', 'fff'),
('base', 'Makarov PM 9x18PM pistol'),
('parts', 
{'дульный тормоз': 'SBEU KOMAR', 
'пистолетная рукоять': 'Standard M4 Grip', 
'приклад': 'Magpul CTR', 'прицелы': 'Vortex Razor', 
'цевьё': 'Standard M4 Handguard'}), 
('stats', {'ergo': 71, 'recoil': 81, 'accuracy': 1}), 
('tags', 'CQB'), 
('date', '02.07.2025, 02:41:15'), 
('image', 'https://assets.tarkov.dev/5448bd6b4bdc2dfc2f8b4569-image.webp')])
"""