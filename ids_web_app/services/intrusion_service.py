import random
from extensions import db, socketio
from models.intrusion import IntrusionLog

def generate_fake_intrusion():
    intrusion = IntrusionLog(
        source_ip=f"192.168.1.{random.randint(1,255)}",
        destination_ip="10.0.0.5",
        port=random.choice([22,80,443,3389]),
        protocol="TCP",
        threat_score=random.uniform(0.5, 1.0),
        category_id=1
    )
    db.session.add(intrusion)
    db.session.commit()

    socketio.emit("new_intrusion", {
        "source_ip": intrusion.source_ip,
        "threat_score": intrusion.threat_score
    })