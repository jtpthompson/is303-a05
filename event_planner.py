'''
Jonathan Thompson
IS 303 - A05

Event Planner
This program models a Calendar that holds a list of events.
Users can add events, find events by date, check conflicts, check the next upcoming event, and display all events.

Inputs:
- Event name, date, and start and end times. (hardcoded for demonstration)

Processes:
- Event class: stores event name, date, time; displays info;
- Calendar class: stores calendar name; stores events in a list; adds events; sorts events by date; finds an event by date; checks for conflicting events; checks the next upcoming event; can display all of the events in the calendar

Outputs:
- Each events's info, total events, conflicting events, next upcoming event, and event by a specific date (also hardcoded for demonstration).
'''

from datetime import datetime

class Event:
    def __init__(self, name, date, start_time, end_time):
        self.name = name
        self.date = datetime.strptime(date, "%Y-%m-%d").date()
        self.start_time = datetime.strptime(start_time, "%H:%M").time()
        self.end_time = datetime.strptime(end_time, "%H:%M").time()
    
    def __str__(self):
        return f"{self.name} on {self.date} from {self.start_time} to {self.end_time}"

class Calendar:
    def __init__(self, name):
        self.name = name
        self.events = []

    def add_event(self, event):
        """Add an event object to the calendar."""
        self.events.append(event)
        self.sort_events()

    def retrieve_event_datetime(self, event):
        """Retrieve the date and start time of an event."""
        return (event.date, event.start_time)

    def sort_events(self):
        """Sort the list of events by date."""
        self.events.sort(key=self.retrieve_event_datetime)

    def find_event_by_date(self, date):
        """Find an event based on its date."""
        date = datetime.strptime(date, "%Y-%m-%d").date()
        event_found = False
        event_found_list = []
        for event in self.events:
            if event.date == date:
                event_found = True
                event_found_list.append(event)
        if event_found == False:
            print(f"There are no events on {date}")
        else:
            print(f"{'-'*35}")
            print(f"Events on {date}:")
            for event in event_found_list:
                print(event)
            print(f"{'-'*35}")

    def identify_conflicting_events(self):
        """Identify which dates conflict with each other."""
        master_conflicting_events = []
        for i in range(len(self.events)):
            conflicting_events = []
            conflict_found = False
            for j in range(i+1, len(self.events)):
                if self.events[j].date == self.events[i].date and self.events[j].start_time < self.events[i].end_time and self.events[i].start_time < self.events[j].end_time:
                    conflict_found = True
                    conflicting_events.append(self.events[j].name)
            if conflict_found == True:
                conflicting_events = ", ".join(conflicting_events)
                master_conflicting_events.append(f"{self.events[i].name} conflicts with {conflicting_events}")
                # print(f"{self.events[i].name} conflicts with {conflicting_events}")
        return master_conflicting_events

    def get_next_event(self):
        """Retrieve the next upcoming date."""
        if not self.events:
            return f"No events in {self.name}"
        next_event = self.events[0]
        return next_event

    def display_summary(self):
        """Display a summary of the events in the Calendar."""
        conflicts = self.identify_conflicting_events()
        summary = f"{self.name} Summary:\n"
        summary += f"{'='*35}\n"
        summary += f"There are {len(self.events)} Total Events in {self.name}\n"
        summary += f"All Events:\n"
        summary += f"{'\n'.join(map(str, self.events))}\n"
        summary += f"{'-'*35}\n"
        summary += f"There are {len(conflicts)} conflicting events:\n"
        summary += f"{'\n'.join(conflicts)}\n"
        summary += f"{'-'*35}\n"
        summary += f"Next upcoming event:\n"
        summary += f"{self.get_next_event()}\n"
        summary += f"{'-'*35}\n"
        summary += f"End Summary\n"
        summary += f"{'='*35}\n"
        return summary

    def __str__(self):
        return f"{self.display_summary()}"



jt_calendar = Calendar("Jonathan's Schedule")


event_1 = Event("Wedding Reception", "2026-05-29", "19:00", "20:30")
event_2 = Event("Evening Class", "2026-06-01", "17:00", "18:30")
event_3 = Event("Job Interview", "2026-06-01", "10:00", "14:00")
event_4 = Event("Date in the Park", "2026-06-02", "13:00", "15:45")

conflict_event_1 = Event("Wedding Reception Conflict", "2026-05-29", "20:00", "20:30")
conflict_event_2 = Event("Evening Class Conflict", "2026-06-01", "18:00", "18:30")
conflict_event_3 = Event("Job Interview Conflict A", "2026-06-01", "10:30", "11:00")
conflict_event_4 = Event("Job Interview Conflict B", "2026-06-01", "12:00", "13:00")

jt_calendar.add_event(event_1)
jt_calendar.add_event(event_2)
jt_calendar.add_event(event_3)
jt_calendar.add_event(event_4)

jt_calendar.add_event(conflict_event_1)
jt_calendar.add_event(conflict_event_2)
jt_calendar.add_event(conflict_event_3)
jt_calendar.add_event(conflict_event_4)


jt_calendar.find_event_by_date("2026-06-01")
jt_calendar.find_event_by_date("2027-06-01")
print()
print()
print(jt_calendar)