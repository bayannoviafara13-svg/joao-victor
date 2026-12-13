require 'sketchup.rb'
require 'extensions.rb'
ext = SketchupExtension.new('MarcenariaPro AI Render', 'marcenariapro_ai/main')
ext.version = '1.0.0'
ext.creator = 'MarcenariaPro'
Sketchup.register_extension(ext, true)
