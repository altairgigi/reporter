from collections.abc import Iterable, Mapping, Sequence
from datetime import datetime
import src.templates as templates

def _as_dict(value):
	return value if isinstance(value, Mapping) else {}

def _as_row(value):
	if value is None or isinstance(value, (str, bytes, Mapping)):
		return []
	if not isinstance(value, Iterable):
		return []
	return list(value)

def _cell_at(row, index):
	if isinstance(row, Sequence) and not isinstance(row, (str, bytes)):
		if index < len(row):
			return row[index]
	return ""

def format(data):
	payload = _as_dict(data)
	
	strings = [
        templates.HEADER,
        _format_heading(_as_dict(payload.get("heading"))),
        templates.BOX_START,
        _format_population_section(_as_dict(payload.get("population"))),
        _format_text_section(templates.OFFICERS_UPDATES, _as_dict(payload.get("officers"))),
        _format_text_section(templates.MODERATION_UPDATES, _as_dict(payload.get("moderation"))),
        _format_text_section(templates.CABINET_UPDATES, _as_dict(payload.get("cabinet"))),
        _format_text_section(templates.COMMISSION_UPDATES, _as_dict(payload.get("commission"))),
        templates.WA_SECTION_HEADING,
        _format_a_table(templates.GA_TABLE, _as_dict(payload.get("ga"))),
        _format_a_table(templates.SC_TABLE, _as_dict(payload.get("sc"))),
        _format_b_table(templates.AUTHORSHIPS_TABLE, _as_dict(payload.get("authorships"))),
        _format_poll_section(_as_dict(payload.get("poll"))),
        templates.BOX_END,
        templates.FOOTER,
    ]

	return "".join(strings)

def _format_heading(heading):
	heading_data = _as_dict(heading)

	return templates.REPORT_HEADING.format(
        month=heading_data.get("month"),
        year=heading_data.get("year")
    )

def _set_change(current, past):
	if current is None or past is None:
		return ""

	if isinstance(current, str) and not current.strip():
		return ""
	if isinstance(past, str) and not past.strip():
		return ""

	try:
		c = float(current)
		p = float(past)
	except TypeError:
		return "Wrong Type"
	except ValueError:
		return "Missing Values"
	
	diff = c - p
	
	if c >= p:
		return templates.GREEN.format(num=f"{diff:3.f}")
	
	return templates.RED.format(num=f"{abs(diff):3.f}")

def _format_population_section(data):
	pop_data = _as_dict(data)

	return templates.POPULATION_SECTION.format(
		pop=pop_data.get("current_pop"),
		pop_change=_set_change(pop_data.get("current_pop"), pop_data.get("past_pop")),
		wa=pop_data.get("current_wa"),
		wa_change=_set_change(pop_data.get("current_wa"), pop_data.get("past_wa")),
		endo=pop_data.get("current_endo"),
		endo_change=_set_change(pop_data.get("current_endo"), pop_data.get("past_endo")),
		yield_rate=pop_data.get("current_yield"),
		yield_change=_set_change(pop_data.get("current_yield"), pop_data.get("past_yield")),
	)

def _format_text_section(template, data):
	section_data = _as_dict(data)
	return template.format(text=section_data.get("text"))

def _format_a_table(template, data):
	table_data = _as_dict(data)
	rows = []

	if table_data.get("active") is True:
		for row in table_data.get("table"):
			if not isinstance(row, Sequence) or isinstance(row, (str, bytes)):
				continue

			vote_raw = _cell_at(row, 2)
			if vote_raw == "FOR":
				vote = templates.FOR
			elif vote_raw == "AGAINST":
				vote = templates.AGAINST
			else:
				vote = ""

			rows.append(
				templates.A_TABLE_ROW.format(
					resolution=_cell_at(row, 0), 
					author=_cell_at(row, 1),
					vote=vote
				)
			)

		return template.format(rows="".join(rows))
	return ""

def _format_b_table(template, data):
	table_data = _as_dict(data)
	rows = []

	if table_data.get("active") is True:
		for row in table_data.get("table"):
			if not isinstance(row, Sequence) or isinstance(row, (str, bytes)):
				continue

			rows.append(
				templates.B_TABLE_ROW.format(
					resolution=_cell_at(row, 0),
					author=_cell_at(row, 1)
				)
			)

		return template.format(rows="".join(rows))
	return ""

def _format_poll_results(data):
	results = []

	for result in _as_row(data):
		if not isinstance(result, Mapping):
			continue

		results.append(
			templates.RESULT.format(
				officer=result.get("officer"),
				vote=result.get("vote")
			)
		)

	return "".join(results)

def _format_poll_section(data):
	poll_data = _as_dict(data)
	votes = _as_dict(poll_data.get("votes"))

	return templates.APPROVAL_SECTION.format(
		valid_votes=votes.get("valid_votes"),
		total_votes=votes.get("total_votes"),
		ratings_list= _format_poll_results(poll_data.get("officers")),
		image_url=poll_data.get("image_url"),
		update_date=datetime.now().strftime("%B %d")
	)