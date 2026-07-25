class User(db.Model):
    __tablename__="users"
    id = db.Column(db.integer, primary_key=True)
    fullname= db.Column(db.string(120))
    email = db.Column(db.String(120),unique=True, nullable=False)
    phone=db.Column(db.integer, unique=True)
    role=db.Column(db.String)
    checkpoint_id=db.Column(db.integer, foreign_key=True)
    password=db.Column(db.String(50))
    created_at=db.Column(db.Datetime, default=lambda: datetime.now(timezone.utc))
    checkpoint=db.relationship(
        "Checkpoints", backref="user", cascade="all, delete-orphan",lazy=True
    )

    def __repr__(self):
        return f"<User {self.id} {self.fullname}>"