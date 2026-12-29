use crawlora_starbucks::{Client, ModelStarbucksMenuResponseDoc, StarbucksMenuParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .starbucks
        .menu(StarbucksMenuParams {
            ..Default::default()
        })
        .await?;
    let data: ModelStarbucksMenuResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
