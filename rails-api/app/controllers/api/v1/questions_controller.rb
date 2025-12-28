module Api
  module V1
    class QuestionsController < ApplicationController
      include HTTParty
      base_uri "http://127.0.0.1:8000"

      def create
        store_id = params[:store_id]
        question = params[:question]

        if store_id.blank? || question.blank?
          return render json: { error: "store_id and question are required" }, status: :bad_request
        end

        response = self.class.post(
          "/analyze",
          headers: { "Content-Type" => "application/json" },
          body: {
            store_id: store_id,
            question: question
          }.to_json
        )

        render json: response.parsed_response
      end
    end
  end
end