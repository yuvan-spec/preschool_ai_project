class Recommendations:
    def generate_classroom_activities(self, learning_types):
        recommendations = []
        if learning_types['visual'] > 50:
            recommendations.append("Use visual aids like charts and images.")
        if learning_types['auditory'] > 50:
            recommendations.append("Incorporate songs or verbal storytelling.")
        if learning_types['kinesthetic'] > 50:
            recommendations.append("Allow hands-on activities and movement-based tasks.")

        return recommendations
