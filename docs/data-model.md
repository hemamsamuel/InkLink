# Data model

```mermaid
erDiagram
    USER ||--|| PROFILE : has
    USER ||--o{ AVAILABILITY : "tutor opens"
    USER ||--o{ APPOINTMENT : "student books"
    AVAILABILITY ||--o{ APPOINTMENT : "is booked by"
    APPOINTMENT ||--o| SESSION_REPORT : "ends with"

    PROFILE {
        string role "student, tutor, admin"
    }
    AVAILABILITY {
        datetime start_time
        datetime end_time
    }
    APPOINTMENT {
        string status "booked, completed, cancelled, no_show"
        string mode "in_person, online"
        string topic
        text draft_notes
    }
    SESSION_REPORT {
        text summary
    }
```

## How it works

- A **tutor** opens an **availability** slot (one block of time).
- A **student** books that slot, which creates an **appointment**.
- A slot counts as open when it has no appointment, or only cancelled ones. This is the `is_open` property on `Availability`.
- After the session, the tutor writes a **session report**.

## Decisions to revisit

- One slot is one appointment. Later we may want long blocks that split into several appointments.
- Roles live on `Profile`. Later this could become Django groups and permissions.
