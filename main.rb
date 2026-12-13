require 'sketchup.rb'
module MarcenariaProAI
  def self.open
    @dialog = UI::HtmlDialog.new(dialog_title: 'MarcenariaPro AI Render', width: 620, height: 760, style: UI::HtmlDialog::STYLE_DIALOG)
    @dialog.set_file(File.join(__dir__, 'index.html'))
    @dialog.add_action_callback('capture') do |_|
      path = UI.savepanel('Salvar cena PNG', '', 'cena.png')
      if path
        ok = Sketchup.active_model.active_view.write_image(filename: path, width: 1536, height: 1024, antialias: true)
        UI.messagebox(ok ? 'Cena salva. Importe no ComfyUI.' : 'Falha ao salvar cena.')
      end
    end
    @dialog.add_action_callback('comfy') { |_| UI.openURL('http://127.0.0.1:8188') }
    @dialog.show
  end
  unless file_loaded?(__FILE__)
    UI.menu('Extensions').add_item('MarcenariaPro AI Render') { self.open }
    file_loaded(__FILE__)
  end
end
