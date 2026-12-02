import dash
from dash import dcc, html, dash_table  # Добавили dash_table
import pandas as pd
import plotly.express as px

# 1. Загрузка данных
df = pd.read_csv('data.csv')

app = dash.Dash(__name__)

# 2. Структура дашборда
app.layout = html.Div([
    html.H1("Финансовый дашборд транспортной компании (Beta)", style={'textAlign': 'center'}),
    
    html.Label("Выберите период анализа:"),
    dcc.Dropdown(
        id='period-dropdown',
        options=[
            {'label': 'Месяц', 'value': 'M'},
            {'label': 'Квартал', 'value': 'Q'},
            {'label': 'Год', 'value': 'Y'}
        ],
        value='M',
        clearable=False
    ),
    
    dcc.Graph(id='line-chart'),
    dcc.Graph(id='pie-chart'),
    dcc.Graph(id='bar-chart'),
    
    # ДОБАВЛЯЕМ 5-Й ЭЛЕМЕНТ: Таблица
    html.H3("Ключевые финансовые показатели:"),
    dash_table.DataTable(
        id='data-table',
        columns=[{"name": i, "id": i} for i in df.columns],
        data=df.to_dict('records'),
        style_table={'overflowX': 'auto'},
        style_cell={'textAlign': 'left', 'padding': '10px'}
    )
])

# 3. Коллбэк для обновления графиков
@app.callback(
    dash.Output('line-chart', 'figure'),
    dash.Output('pie-chart', 'figure'),
    dash.Output('bar-chart', 'figure'),
    dash.Input('period-dropdown', 'value')
)
def update_dashboard(period):
    fig_line = px.line(df, x='Дата', y='Прибыль', title='Динамика доходов и расходов')
    fig_pie = px.pie(df, names='Категория', values='Сумма', title='Структура расходов')
    fig_bar = px.bar(df, x='Дата', y='Прибыль', title='Анализ прибыли')
    
    return fig_line, fig_pie, fig_bar

if __name__ == '__main__':
    app.run(debug=True)